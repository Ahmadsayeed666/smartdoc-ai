<div align="center">

# 📄 SmartDoc AI
### Automated Event-Driven Document Processing Pipeline on Azure

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Microsoft Azure](https://img.shields.io/badge/Microsoft_Azure-0078D4?style=for-the-badge&logo=microsoft-azure&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI%2FCD-2088FF?style=for-the-badge&logo=github-actions&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)

</div>

---

## 📌 Overview
**SmartDoc AI** is an automated, event-driven cloud AI pipeline built with **Python**, **Microsoft Azure AI Document Intelligence**, **Azure Blob Storage**, and **GitHub Actions (CI/CD)**.

Whenever a supported document or image is pushed to the `uploads/` folder, GitHub Actions automatically triggers the pipeline, extracts text and metadata using Azure AI, and stores the structured JSON output in Azure Blob Storage.

---

## 🏗️ Architecture Diagram

```mermaid
flowchart LR
    A[📤 Upload File<br/>PDF / Office / Image] --> B[📁 GitHub Repo<br/>uploads/ folder]
    B --> C[⚙️ GitHub Actions<br/>smartdoc.yml]
    C --> D[🐍 Python Script<br/>test_smartdoc.py]
    D --> E[🧠 Azure AI<br/>Document Intelligence]
    E --> F[📦 Azure Blob Storage<br/>processed/ JSON]

\# SmartDoc AI — Automated Azure Document Processing Pipeline



An automated, event-driven document processing pipeline built with \*\*Python\*\*, \*\*Microsoft Azure AI Document Intelligence\*\*, \*\*Azure Blob Storage\*\*, and \*\*GitHub Actions (CI/CD)\*\*.



Whenever a supported document is pushed to the `uploads/` folder, GitHub Actions automatically triggers the pipeline to extract text and metadata using Azure AI and store the structured JSON output in Azure Blob Storage.



\## Supported File Formats

\- \*\*Documents:\*\* `.pdf`, `.docx`, `.xlsx`, `.pptx`

\- \*\*Images:\*\* `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`, `.heif`



\## Architecture \& Workflow

1\. \*\*Trigger:\*\* Push any supported file to `uploads/` on the `main` branch (or trigger manually via `workflow\_dispatch`).

2\. \*\*Automation:\*\* GitHub Actions runs `test\_smartdoc.py` securely using repository secrets.

3\. \*\*AI Extraction:\*\* Azure AI Document Intelligence (`prebuilt-read` model on Free F0 tier) extracts text and page counts.

4\. \*\*Cloud Storage:\*\* Structured `.json` results are automatically uploaded to the `processed` container in Azure Blob Storage.



\## Azure Resources Used

\- \*\*Resource Group:\*\* `rg-smartdoc-ai` (East US)

\- \*\*Document Intelligence:\*\* `di-smartdoc-ai` (Free F0)

\- \*\*Storage Account:\*\* `stsmartdocai2026` (Standard, General-purpose v2)



\## Setup for Your Own Azure Account

1\. Clone this repository.

2\. Add the following \*\*Repository Secrets\*\* in GitHub (`Settings` → `Secrets and variables` → `Actions`):

&#x20;  - `DI\_ENDPOINT`

&#x20;  - `DI\_KEY`

&#x20;  - `STORAGE\_CONNECTION\_STRING`

3\. Upload any supported file into `uploads/` and push to `main`.

4\. Check the \*\*Actions\*\* tab and your Azure Storage `processed` container for the JSON output!



\## Tech Stack

\- Python 3.11

\- Microsoft Azure (AI Document Intelligence \& Blob Storage)

\- GitHub Actions (CI/CD Automation)

