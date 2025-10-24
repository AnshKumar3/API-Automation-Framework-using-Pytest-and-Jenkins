# 🚀 Simple API Automation Framework

A streamlined API testing framework using **Python**, **Pytest**, and **Jenkins** with **Azure** integration.

## 📁 Project Structure

```
simple-api-framework/
├── tests/                     # Test modules
│   ├── test_users.py          # Users API tests
│   ├── test_posts.py          # Posts API tests
│   └── __init__.py
├── utils/                     # Utility modules
│   ├── api_client.py          # Simple HTTP client
│   ├── azure_uploader.py      # Azure Blob Storage uploader
│   └── __init__.py
├── reports/                   # Generated reports
├── run_simple_tests.py        # Test runner script
├── simple_requirements.txt    # Dependencies
├── simple_pytest.ini          # Pytest configuration
├── simple_jenkinsfile         # Jenkins pipeline
├── simple_env.example         # Environment variables
└── SIMPLE_README.md           # This file
```

## 🚀 Quick Start

### 1. Setup
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r simple_requirements.txt

# Setup environment
cp simple_env.example .env
# Edit .env with your Azure connection string
```

### 2. Run Tests
```bash
# Run all tests
python run_simple_tests.py

# Or run with pytest directly
pytest tests/test_users.py tests/test_posts.py -v
```

### 3. View Reports
- HTML Report: `reports/report.html`
- Coverage Report: `reports/coverage_html/index.html`

## ☁️ Azure Integration

### Setup Azure Storage
1. Create Azure Storage Account
2. Get connection string
3. Update `.env` file:
```bash
AZURE_STORAGE_CONNECTION_STRING=your-connection-string
AZURE_CONTAINER_NAME=test-reports
```

### Upload Reports
Reports are automatically uploaded to Azure Blob Storage after test execution.

## 🔄 Jenkins Pipeline

### Setup Jenkins
1. Install required plugins:
   - Pipeline
   - HTML Publisher
   - JUnit

2. Create pipeline job and use `simple_jenkinsfile`

3. Add credentials:
   - `azure-storage-connection-string`

### Pipeline Stages
1. **Checkout** - Get source code
2. **Setup** - Install dependencies
3. **Test** - Run test suite
4. **Upload to Azure** - Store reports in Azure

## 🧪 Test Coverage

### Users API (ReqRes)
- ✅ GET /users - List users
- ✅ GET /users/{id} - Get single user
- ✅ POST /users - Create user
- ✅ PUT /users/{id} - Update user
- ✅ DELETE /users/{id} - Delete user

### Posts API (JSONPlaceholder)
- ✅ GET /posts - List posts
- ✅ GET /posts/{id} - Get single post
- ✅ POST /posts - Create post
- ✅ PUT /posts/{id} - Update post
- ✅ DELETE /posts/{id} - Delete post

## 📊 Features

- **Simple API Client** - Easy HTTP requests
- **Azure Integration** - Automatic report uploads
- **Jenkins Pipeline** - CI/CD automation
- **HTML Reports** - Visual test results
- **Coverage Reports** - Code coverage metrics
- **Test Markers** - Smoke and API test categories

## 🛠 Customization

### Add New Tests
```python
# In test_users.py or test_posts.py
@pytest.mark.api
def test_new_endpoint(api_client):
    response = api_client.get("/new-endpoint")
    assert response is not None
```

### Modify API Client
```python
# In api_client.py
def patch(self, endpoint: str, data=None):
    url = f"{self.base_url}/{endpoint.lstrip('/')}"
    response = self.session.patch(url, json=data)
    response.raise_for_status()
    return response.json()
```

## 🔧 Configuration

### Pytest Configuration
Edit `simple_pytest.ini` to customize test execution:
```ini
[tool:pytest]
testpaths = .
addopts = --html=reports/report.html --self-contained-html -v
markers =
    smoke: smoke tests
    api: api tests
```

### Environment Variables
Edit `.env` file for configuration:
```bash
AZURE_STORAGE_CONNECTION_STRING=your-connection-string
AZURE_CONTAINER_NAME=test-reports
```

## 📈 Usage Examples

### Run Specific Tests
```bash
# Run only smoke tests
pytest -m smoke

# Run only API tests
pytest -m api

# Run specific test file
pytest tests/test_users.py
```

### Generate Reports
```bash
# Run with coverage
pytest --cov=utils.api_client --cov-report=html

# Run with HTML report
pytest --html=reports/report.html
```

## 🐛 Troubleshooting

### Common Issues
1. **Azure Connection Error**: Check connection string in `.env`
2. **Test Failures**: Check API endpoints are accessible
3. **Import Errors**: Ensure virtual environment is activated

### Debug Mode
```bash
# Run with verbose output
pytest -v -s

# Run with debug logging
pytest --log-cli-level=DEBUG
```

## 📚 Next Steps

1. **Add More Tests** - Extend test coverage
2. **Customize Reports** - Modify report formats
3. **Add Notifications** - Slack/Email alerts
4. **Scale Testing** - Add more API endpoints

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Add tests for new features
4. Submit pull request

---

**Happy Testing! 🚀**

This simplified framework provides all the essential features for API testing with Azure integration in a clean, easy-to-understand package.
