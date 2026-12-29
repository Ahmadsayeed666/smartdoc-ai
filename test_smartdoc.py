import os
import json
from azure.core.credentials import AzureKeyCredential
from azure.ai.formrecognizer import DocumentAnalysisClient
from azure.storage.blob import BlobServiceClient

DI_ENDPOINT = os.environ["DI_ENDPOINT"]
DI_KEY = os.environ["DI_KEY"]
STORAGE_CONNECTION_STRING = os.environ["STORAGE_CONNECTION_STRING"]

UPLOADS_DIR = "uploads"
CONTAINER_NAME = "processed"
SUPPORTED_EXTS = {".pdf", ".docx", ".xlsx", ".pptx", ".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".heif"}

def analyze_file(client, file_path):
    filename = os.path.basename(file_path)
    ext = os.path.splitext(filename)[1].lower()
    is_invoice = "invoice" in filename.lower() or filename.lower().startswith("document")
    model_id = "prebuilt-invoice" if is_invoice else "prebuilt-read"

    with open(file_path, "rb") as f:
        poller = client.begin_analyze_document(model_id=model_id, document=f)
        result = poller.result()

    output = {
        "file_name": filename,
        "file_type": ext,
        "model_used": model_id,
        "pages_count": len(result.pages),
        "content": result.content,
    }

    if is_invoice and result.documents:
        inv = result.documents[0].fields
        output["invoice_fields"] = {
            "vendor_name": inv.get("VendorName").value if inv.get("VendorName") else None,
            "invoice_id": inv.get("InvoiceId").value if inv.get("InvoiceId") else None,
            "invoice_date": str(inv.get("InvoiceDate").value) if inv.get("InvoiceDate") else None,
            "invoice_total": str(inv.get("InvoiceTotal").value) if inv.get("InvoiceTotal") else None,
        }

    return output

def main():
    doc_client = DocumentAnalysisClient(endpoint=DI_ENDPOINT, credential=AzureKeyCredential(DI_KEY))
    blob_service = BlobServiceClient.from_connection_string(STORAGE_CONNECTION_STRING)
    container_client = blob_service.get_container_client(CONTAINER_NAME)

    if not os.path.isdir(UPLOADS_DIR):
        print(f"Directory '{UPLOADS_DIR}' not found.")
        return

    for filename in os.listdir(UPLOADS_DIR):
        file_path = os.path.join(UPLOADS_DIR, filename)
        ext = os.path.splitext(filename)[1].lower()
        if not os.path.isfile(file_path) or ext not in SUPPORTED_EXTS:
            continue

        print(f"Processing {filename}...")
        data = analyze_file(doc_client, file_path)
        blob_name = f"{os.path.splitext(filename)[0]}_result.json"
        container_client.upload_blob(
            name=blob_name,
            data=json.dumps(data, indent=2, ensure_ascii=False),
            overwrite=True,
        )
        print(f"Saved {blob_name} (model: {data['model_used']})")

if __name__ == "__main__":
    main()
