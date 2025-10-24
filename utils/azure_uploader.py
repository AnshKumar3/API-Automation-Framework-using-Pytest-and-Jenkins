"""
Simple Azure Blob Storage uploader for test reports.
"""

import os
from pathlib import Path
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv

load_dotenv()

class AzureUploader:
    def __init__(self):
        self.connection_string = os.getenv('AZURE_STORAGE_CONNECTION_STRING')
        self.container_name = os.getenv('AZURE_CONTAINER_NAME', 'test-reports')
        
        if not self.connection_string:
            raise ValueError("AZURE_STORAGE_CONNECTION_STRING environment variable is required")
        
        self.blob_service_client = BlobServiceClient.from_connection_string(self.connection_string)
        self._ensure_container_exists()
    
    def _ensure_container_exists(self):
        """Create container if it doesn't exist"""
        try:
            self.blob_service_client.create_container(self.container_name)
        except Exception:
            pass  # Container already exists
    
    def upload_file(self, local_file_path: str, blob_name: str):
        """Upload a file to Azure Blob Storage"""
        blob_client = self.blob_service_client.get_blob_client(
            container=self.container_name, 
            blob=blob_name
        )
        
        with open(local_file_path, "rb") as data:
            blob_client.upload_blob(data, overwrite=True)
        
        return blob_client.url
    
    def upload_reports(self, reports_dir: str = "reports"):
        """Upload all report files to Azure"""
        reports_path = Path(reports_dir)
        if not reports_path.exists():
            return []
        
        uploaded_urls = []
        for file_path in reports_path.rglob("*"):
            if file_path.is_file():
                blob_name = f"reports/{file_path.name}"
                url = self.upload_file(str(file_path), blob_name)
                uploaded_urls.append(url)
        
        return uploaded_urls
