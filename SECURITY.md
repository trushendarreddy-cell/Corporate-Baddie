# Security Policy

## Supported versions

Security fixes are currently targeted at the active development branch and the latest published source state. This project does not yet publish a formal release support matrix.

## Reporting a vulnerability

Please do not open a public issue containing exploit details, credentials, private datasets, or information that could put users at risk.

Contact the maintainer privately at **trushendarreddy@gmail.com** with:

- A concise description of the affected component.
- Steps to reproduce the issue.
- Potential impact and any relevant version or commit.
- A suggested mitigation, if known.

Allow reasonable time for investigation and remediation before public disclosure.

## Security considerations

CorporateBaddie is currently intended for local development and evaluation. It does not yet implement application authentication, authorization, tenant isolation, or production rate limiting. Do not expose the API to untrusted networks or process confidential business data in an unreviewed deployment.

Never commit API keys, access tokens, private datasets, or local environment files. Use synthetic data for public demonstrations and test cases.
