import os
import json
from pathlib import Path
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.ai.formrecognizer import DocumentAnalysisClient
from azure.storage.blob import BlobServiceClient

load_dotenv()

di_endpoint = os.getenv("DI_ENDPOINT")
di_key = os.getenv("DI_KEY")
storage_conn_str = os.getenv("STORAGE_CONNECTION_STRING")

UPLOADS_DIR = Path("uploads")
SUPPORTED_EXTENSIONS = {
    ".pdf", ".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".heif",
    ".docx", ".xlsx", ".pptx"
}

doc_client = DocumentAnalysisClient(
    endpoint=di_endpoint, credential=AzureKeyCredential(di_key)
)
blob_service = BlobServiceClient.from_connection_string(storage_conn_str)

files = [
    f for f in UPLOADS_DIR.iterdir()
    if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS
]

if not files:
    print("No supported files found in uploads/.")
    exit(0)

for file_path in files:
    print(f"Processing: {file_path.name}...")
    with open(file_path, "rb") as f:
        poller = doc_client.begin_analyze_document("prebuilt-read", document=f)
        result = poller.result()

    extracted_data = {
        "file_name": file_path.name,
        "file_type": file_path.suffix.lower(),
        "content": result.content,
        "pages_count": len(result.pages),
    }

    blob_name = f"{file_path.stem}_result.json"
    blob_client = blob_service.get_blob_client(container="processed", blob=blob_name)
    blob_client.upload_blob(
        json.dumps(extracted_data, ensure_ascii=False, indent=2),
        overwrite=True,
    )
    print(f"✅ Saved: processed/{blob_name}")