#!/usr/bin/env python3
"""
Simple test runner for the API Automation Framework.
"""

import subprocess
import sys
import os
from pathlib import Path

def run_tests():
    """Run the test suite"""
    print("🚀 Running API Automation Tests...")
    
    # Create reports directory
    Path("reports").mkdir(exist_ok=True)
    
    # Run pytest
    cmd = [
        sys.executable, "-m", "pytest",
        "tests/test_users.py", "tests/test_posts.py",
        "--html=reports/report.html",
        "--self-contained-html",
        "--cov=utils.api_client",
        "--cov-report=html:reports/coverage_html",
        "--junitxml=reports/junit.xml",
        "-v"
    ]
    
    try:
        result = subprocess.run(cmd, check=True)
        print("✅ Tests completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Tests failed with exit code {e.returncode}")
        return False

def upload_to_azure():
    """Upload reports to Azure"""
    try:
        from utils.azure_uploader import AzureUploader
        uploader = AzureUploader()
        urls = uploader.upload_reports("reports")
        print(f"✅ Uploaded {len(urls)} files to Azure")
        return True
    except Exception as e:
        print(f"⚠️ Azure upload failed: {e}")
        return False

def main():
    """Main function"""
    print("🧪 Simple API Automation Framework")
    print("=" * 40)
    
    # Run tests
    if run_tests():
        print("\n📊 Test results saved to reports/ directory")
        
        # Upload to Azure
        upload_to_azure()
        
        print("\n✨ All done! Check the reports/ directory for results.")
    else:
        print("\n❌ Tests failed. Check the output above for details.")
        sys.exit(1)

if __name__ == "__main__":
    main()
