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

## 📄 Sample Output (`Document_result.json`)
Below is an actual structured JSON output extracted automatically by **Azure AI Document Intelligence** and saved in Azure Blob Storage (`processed/` container):

```json
{
  "file_name": "Document.pdf",
  "file_type": ".pdf",
  "model_used": "prebuilt-invoice",
  "pages_count": 1,
  "content": "INVOICE #INV-2026-0842\nDate: December 29, 2026\nDue Date: January 12, 2027\nFrom:\nCloudTech Solutions Ltd.\nKuwait City, Kuwait\nbilling@cloudtech-demo.com\nBill To:\nSmartDoc AI Enterprise\nEast US Region\nDescription\nQty Unit Price Total\nAzure Cloud Architecture Review\n1\n$450.00\n$450.00\nAI Document Pipeline Deployment\n2\n$300.00\n$600.00\nGitHub Actions CI/CD Automation\n1\n$250.00\n$250.00\nSecurity & Secrets Audit\n1\n$200.00\n$200.00\nSubtotal: $1,500.00\nTax (0%): $0.00\nTotal Due: $1,500.00\nPayment Terms: Net 14 Days\nThank you for your business!",
  "invoice_fields": {
    "vendor_name": "CloudTech Solutions Ltd.",
    "invoice_id": null,
    "invoice_date": "2026-12-29",
    "invoice_total": "$1500.0"
  }
}
```
---

## 📸 Screenshots
- **GitHub Actions Pipeline:**
  ![Workflow Run](docs/actions-success.png?v=2)
- **Azure Processed Output:**
  ![Azure Blob](docs/azure-processed.png?v=2)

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
