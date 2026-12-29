# Security Policy

## Credential & Secret Management
This repository **never** stores API keys, connection strings, or `.env` files in source control.
- Local secrets are excluded via `.gitignore`.
- Cloud credentials are stored exclusively in **GitHub Repository Secrets** (`DI_ENDPOINT`, `DI_KEY`, `STORAGE_CONNECTION_STRING`).

## Reporting a Vulnerability
If you discover a security issue or accidentally exposed credential in this project, please open a private report or contact the repository owner directly via GitHub before disclosing publicly.
