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
```

---

## ✨ Supported File Formats
| Category | Extensions |
| :--- | :--- |
| **Documents** | `.pdf`, `.docx`, `.xlsx`, `.pptx` |
| **Images** | `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`, `.heif` |

---

## 📸 Screenshots
> Add your screenshots inside a `docs/` folder in the repo, then uncomment the lines below:
- **GitHub Actions Pipeline:** `![Workflow Run](docs/actions-success.png)`
- **Azure Processed Output:** `![Azure Blob](docs/azure-processed.png)`

---

## 🚀 Setup & Configuration

### 1. Azure Resources
- **Resource Group:** `rg-smartdoc-ai` (`East US`)
- **Document Intelligence:** `di-smartdoc-ai` (`Free F0`)
- **Storage Account:** `stsmartdocai2026` (`Standard v2`, container: `processed`)

### 2. GitHub Repository Secrets
Go to `Settings` → `Secrets and variables` → `Actions` and add:
- `DI_ENDPOINT` — Your Azure Document Intelligence endpoint URL
- `DI_KEY` — Your Azure Document Intelligence API key
- `STORAGE_CONNECTION_STRING` — Your Azure Storage Account connection string

### 3. Trigger the Pipeline
Push any supported file into the `uploads/` directory on `main`, or trigger manually from the **Actions** tab via **Run workflow**.

---

## 📄 License
This project is licensed under the [MIT License](LICENSE).
