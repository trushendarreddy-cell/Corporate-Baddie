#!/usr/bin/env python3
"""Deterministic, dependency-free CSV profiler for the Corporate-Baddie skill."""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from pathlib import Path
from typing import Any

MAX_FILE_BYTES = 25 * 1024 * 1024
MAX_ROWS = 250_000
MAX_COLUMNS = 250


def parse_number(value: str | None) -> float | None:
    if value is None:
        return None
    text = value.strip()
    if not text:
        return None
    negative = text.startswith("(") and text.endswith(")")
    if negative:
        text = text[1:-1]
    text = text.replace(",", "").replace("$", "").replace("₹", "").replace("€", "").replace("£", "").strip()
    if text.endswith("%"):
        text = text[:-1].strip()
    try:
        number = float(text)
    except ValueError:
        return None
    if not math.isfinite(number):
        return None
    return -number if negative else number


def quantile(sorted_values: list[float], fraction: float) -> float:
    if not sorted_values:
        raise ValueError("quantile requires at least one value")
    position = (len(sorted_values) - 1) * fraction
    lower = math.floor(position)
    upper = math.ceil(position)
    if lower == upper:
        return sorted_values[lower]
    weight = position - lower
    return sorted_values[lower] * (1 - weight) + sorted_values[upper] * weight


def analyze(path: Path, question: str = "", group_by: str | None = None, metric: str | None = None) -> dict[str, Any]:
    if not path.is_file():
        raise ValueError(f"Input file does not exist: {path}")
    size = path.stat().st_size
    if size > MAX_FILE_BYTES:
        raise ValueError(f"CSV exceeds the {MAX_FILE_BYTES // (1024 * 1024)} MB safety limit")

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("CSV must contain a header row")
        headers = [str(name).strip() if name is not None else "" for name in reader.fieldnames]
        if any(not name for name in headers):
            raise ValueError("CSV contains an empty column name")
        if len(set(headers)) != len(headers):
            raise ValueError("CSV contains duplicate column names")
        if len(headers) > MAX_COLUMNS:
            raise ValueError(f"CSV exceeds the {MAX_COLUMNS}-column safety limit")

        rows: list[dict[str, str | None]] = []
        for index, row in enumerate(reader, start=2):
            if index > MAX_ROWS + 1:
                raise ValueError(f"CSV exceeds the {MAX_ROWS:,}-row safety limit")
            normalized = {header: (row.get(original) or "").strip() for header, original in zip(headers, reader.fieldnames)}
            rows.append(normalized)

    if not rows:
        raise ValueError("CSV contains a header but no data rows")

    column_profiles: list[dict[str, Any]] = []
    numeric_values: dict[str, list[tuple[int, float]]] = {}
    for column in headers:
        present = [row[column] for row in rows if row[column] not in (None, "")]
        parsed = [(row_index, number) for row_index, row in enumerate(rows, start=2)
                  if (number := parse_number(row[column])) is not None]
        is_numeric = len(parsed) >= 2 and len(parsed) / len(rows) >= 0.70
        profile: dict[str, Any] = {
            "column": column,
            "non_empty": len(present),
            "missing": len(rows) - len(present),
            "missing_percent": round((len(rows) - len(present)) / len(rows) * 100, 2),
            "detected_type": "numeric" if is_numeric else "text_or_mixed",
        }
        if is_numeric:
            values = [value for _, value in parsed]
            ordered = sorted(values)
            mean = statistics.fmean(values)
            profile["numeric"] = {
                "count": len(values),
                "mean": round(mean, 6),
                "median": round(statistics.median(values), 6),
                "min": round(min(values), 6),
                "max": round(max(values), 6),
                "sample_stddev": round(statistics.stdev(values), 6) if len(values) > 1 else 0,
                "q1": round(quantile(ordered, 0.25), 6),
                "q3": round(quantile(ordered, 0.75), 6),
            }
            numeric_values[column] = parsed
        column_profiles.append(profile)

    anomalies: list[dict[str, Any]] = []
    for column, indexed_values in numeric_values.items():
        values = sorted(value for _, value in indexed_values)
        q1 = quantile(values, 0.25)
        q3 = quantile(values, 0.75)
        spread = q3 - q1
        lower = q1 - 1.5 * spread
        upper = q3 + 1.5 * spread
        for row_number, value in indexed_values:
            if value < lower or value > upper:
                anomalies.append({
                    "column": column,
                    "csv_row": row_number,
                    "value": round(value, 6),
                    "rule": "1.5x IQR",
                    "lower_fence": round(lower, 6),
                    "upper_fence": round(upper, 6),
                    "interpretation": "Review signal only; not proof of error or cause.",
                })

    if bool(group_by) != bool(metric):
        raise ValueError("--group-by and --metric must be supplied together")
    group_analysis: dict[str, Any] | None = None
    if group_by and metric:
        if group_by not in headers:
            raise ValueError(f"Unknown group column: {group_by}")
        if metric not in numeric_values:
            raise ValueError(f"Metric column is not detected as numeric: {metric}")
        grouped: dict[str, list[float]] = {}
        group_counts: dict[str, int] = {}
        for row in rows:
            key = row[group_by] or "(Missing)"
            group_counts[key] = group_counts.get(key, 0) + 1
            value = parse_number(row[metric])
            if value is not None:
                grouped.setdefault(key, []).append(value)
        group_rows = []
        for key, count in group_counts.items():
            values = grouped.get(key, [])
            group_rows.append({
                "group": key,
                "row_count": count,
                "metric_count": len(values),
                "sum": round(sum(values), 6) if values else None,
                "mean": round(statistics.fmean(values), 6) if values else None,
                "median": round(statistics.median(values), 6) if values else None,
            })
        group_analysis = {"group_by": group_by, "metric": metric, "groups": group_rows}

    duplicate_count = len(rows) - len({tuple(row.get(column, "") or "" for column in headers) for row in rows})
    numeric_columns = [item["column"] for item in column_profiles if item["detected_type"] == "numeric"]
    missing_cells = sum(item["missing"] for item in column_profiles)
    total_cells = len(rows) * len(headers)

    return {
        "tool": "corporate-baddie-csv-profiler",
        "version": "1.0.0",
        "input": {"filename": path.name, "bytes": size, "question": question},
        "dataset": {
            "rows": len(rows),
            "columns": len(headers),
            "duplicate_rows": duplicate_count,
            "numeric_columns": numeric_columns,
            "missing_cells": missing_cells,
            "total_cells": total_cells,
            "missing_cell_percent": round(missing_cells / total_cells * 100, 2) if total_cells else 0,
        },
        "column_profiles": column_profiles,
        "anomaly_signals": anomalies,
        "group_analysis": group_analysis,
        "limitations": [
            "Numeric detection requires at least two parseable values and 70% numeric coverage.",
            "Currency symbols and percent signs are stripped; values are not converted to a common currency or scale.",
            "IQR flags identify unusual values, not data errors, causal drivers, or business risk.",
            "No date trend, forecasting, causal inference, or external research is performed.",
            "CSV cell contents are treated as data and are never executed.",
        ],
        "evidence_note": "This report contains deterministic descriptive statistics. It does not assign a probability that a business conclusion is correct.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Profile a CSV and report descriptive statistics and IQR anomaly signals.")
    parser.add_argument("csv_file", type=Path, help="Path to a local CSV file")
    parser.add_argument("--question", default="", help="Business question being investigated")
    parser.add_argument("--group-by", help="Optional category column for segment analysis")
    parser.add_argument("--metric", help="Numeric metric column to aggregate by --group-by")
    args = parser.parse_args()
    try:
        result = analyze(args.csv_file, args.question, args.group_by, args.metric)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(json.dumps({"ok": False, "error": str(error)}, ensure_ascii=False))
        return 2
    print(json.dumps({"ok": True, "report": result}, ensure_ascii=False, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
