# QA API Testing with Pytest

A comprehensive API testing repository demonstrating strong QA ownership, automated testing practices, and real-world backend testing scenarios.

## 📋 Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [API Test Strategy](#api-test-strategy)
- [Functional vs Contract Testing](#functional-vs-contract-testing)
- [Negative Testing Approach](#negative-testing-approach)
- [Real-World QA Practices](#real-world-qa-practices)
- [Setup](#setup)
- [Running Tests](#running-tests)
- [CI/CD](#cicd)
- [Test Coverage](#test-coverage)

## 🎯 Overview

This repository demonstrates professional API testing practices using:
- **Python 3.8+**
- **Pytest** - Testing framework
- **Requests** - HTTP library
- **pytest-html** - HTML test reporting

**Target API**: [ReqRes API](https://reqres.in) - A hosted REST API for testing

## 📁 Project Structure

```
qa-api-testing-pytest/
├── tests/                      # Test suites
│   ├── conftest.py            # Shared pytest fixtures
│   ├── test_get_users.py      # GET endpoint tests
│   ├── test_create_user.py    # POST endpoint tests
│   ├── test_update_user.py    # PUT/PATCH endpoint tests
│   └── test_negative_cases.py # Negative test scenarios
├── clients/                    # API client abstraction
│   ├── __init__.py            # Package initialization
│   ├── api_client.py          # Centralized HTTP client
│   └── mock_client.py         # Mock API client for testing
├── data/                       # Test data
│   └── test_payloads.json     # Reusable test payloads
├── scripts/                    # Utility scripts
│   └── view_report.py         # Script to view JSON test reports
├── reports/                    # Test reports (generated)
├── .github/workflows/          # CI/CD pipelines
│   └── ci.yml                 # GitHub Actions workflow
├── requirements.txt           # Python dependencies
├── pytest.ini                 # Pytest configuration
├── Makefile                   # Convenience commands
├── .gitignore                 # Git ignore rules
├── LICENSE                    # MIT License
└── README.md                  # This file
```

## 🧪 API Test Strategy

### Test Categories

1. **Functional Tests**
   - Validate API endpoints work as expected
   - Verify request/response handling
   - Check data integrity and field validation

2. **Schema Validation**
   - Ensure response structure matches expected schema
   - Validate data types (int, string, etc.)
   - Verify required fields are present

3. **Negative Tests**
   - Test error handling (404, 400, etc.)
   - Validate edge cases and boundary conditions
   - Test invalid inputs and malformed requests

4. **Regression Tests**
   - Ensure existing functionality remains intact
   - Parametrized tests for multiple scenarios
   - Comprehensive coverage of API endpoints

### Test Implementation Principles

- **Centralized API Client**: All HTTP requests go through `APIClient` class
- **No Hard-coded URLs**: Base URL configured in one place
- **Request/Response Logging**: Automatic logging on failures
- **Parametrized Tests**: Reusable test cases with different inputs
- **Clear Assertions**: Explicit validation of fields and types
- **Test Data Separation**: Payloads stored in JSON files

## 🔄 Functional vs Contract Testing

### Functional Testing (This Project)

**Focus**: Testing the behavior and functionality of the API

- **What it validates**:
  - API endpoints return expected status codes
  - Response data matches business requirements
  - CRUD operations work correctly
  - Error handling is appropriate

- **Example**: 
  ```python
  def test_create_user_response_structure(api_client, test_payloads):
      payload = test_payloads['create_user']
      response = api_client.post('/users', json=payload)
      assert response.status_code == 201
      assert response.json()['name'] == payload['name']
  ```

- **When to use**: 
  - Validating business logic
  - Ensuring features work as intended
  - User-facing functionality verification

### Contract Testing

**Focus**: Testing the API contract/schema compliance

- **What it validates**:
  - Request/response schemas match OpenAPI/Swagger specs
  - Field types and structures are correct
  - API versioning compatibility
  - Schema evolution over time

- **Example** (conceptual):
  ```python
  def test_user_schema_contract(response):
      schema = load_openapi_schema()
      validate(response.json(), schema['components']['schemas']['User'])
  ```

- **When to use**:
  - API versioning and backward compatibility
  - Microservices integration
  - Schema validation in CI/CD
  - Preventing breaking changes

### Key Differences

| Aspect | Functional Testing | Contract Testing |
|--------|-------------------|------------------|
| **Purpose** | Validate behavior | Validate schema compliance |
| **Focus** | "Does it work?" | "Does it match the spec?" |
| **Tools** | Pytest, Requests | Schemathesis, Dredd, Pact |
| **Scope** | End-to-end scenarios | API contract validation |
| **Maintenance** | Business logic changes | Schema changes |

**This project focuses on functional testing**, ensuring the API works correctly for end users, while contract testing would ensure the API matches its specification.

## 🚫 Negative Testing Approach

Negative testing validates that the system handles errors, edge cases, and invalid inputs gracefully.

### Implementation in This Project

1. **Non-existent Resources**
   ```python
   def test_get_nonexistent_user_returns_404(api_client):
       response = api_client.get('/users/999')
       assert response.status_code == 404
   ```

2. **Invalid Parameters**
   - Testing with invalid page numbers
   - Testing with zero or negative IDs
   - Testing with malformed payloads

3. **Edge Cases**
   - Empty payloads
   - Missing required fields
   - Boundary values

4. **Error Status Codes**
   - 404 for not found
   - 400 for bad requests
   - 500 for server errors (if applicable)

### Why Negative Testing Matters

- **Resilience**: Ensures API doesn't crash on invalid input
- **User Experience**: Proper error messages guide users
- **Security**: Prevents potential exploits from malformed requests
- **Reliability**: System handles unexpected scenarios gracefully

## 💼 Real-World QA Practices Demonstrated

This project reflects real-world backend QA work through:

### 1. **Centralized API Client**
- Single source of truth for API interactions
- Consistent error handling and logging
- Easy to update base URLs or add authentication
- Reusable across all test suites

### 2. **Test Organization**
- Logical grouping by functionality (GET, POST, PUT, DELETE)
- Separate file for negative cases
- Clear test class and method naming

### 3. **Data Management**
- Test payloads stored in JSON files
- Easy to update test data without code changes
- Supports multiple test scenarios

### 4. **Parametrized Testing**
- Test multiple scenarios with same test logic
- Reduces code duplication
- Improves test coverage efficiently

### 5. **Comprehensive Assertions**
- Validates status codes
- Checks response structure
- Verifies data types
- Confirms field values match expectations

### 6. **Logging and Debugging**
- Request/response logging on failures
- Clear error messages in assertions
- HTML reports for test results

### 7. **CI/CD Integration**
- Automated test execution on push/PR
- Multi-version Python testing
- Artifact storage for test reports
- Continuous validation of API health

### 8. **Documentation**
- Clear README with setup instructions
- Inline code comments
- Test strategy documentation

## 🚀 Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd qa-api-testing-pytest
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   make install
   # OR
   pip install -r requirements.txt
   ```

## 🏃 Running Tests

### Run All Tests with Mock API (Recommended)
```bash
make test-mock
# OR
USE_MOCK_API=1 pytest tests/ -v
```

**Why use mocks?** The external API (reqres.in) may be blocked or rate-limited, returning 403 errors. Using mocks ensures tests always run successfully and demonstrates the framework's capabilities.

### Run All Tests with Real API
```bash
make test
# OR
pytest tests/ -v
```

**Note:** Real API tests may fail if the API is blocked or unavailable.

### Run Tests with HTML Report
```bash
make test-html
# OR
pytest tests/ -v --html=reports/report.html --self-contained-html
```

### View Test Report (JSON)
```bash
make view-report
# OR
python3 scripts/view_report.py
```

This will display a formatted summary of test results from the JSON report.

### Run Specific Test File
```bash
pytest tests/test_get_users.py -v
```

### Run Specific Test
```bash
pytest tests/test_get_users.py::TestGetUsersList::test_get_users_list_status_code -v
```

### Run with Verbose Output
```bash
make test-verbose
# OR
pytest tests/ -vv -s
```

### Clean Generated Files
```bash
make clean
```

## 🔄 CI/CD

### GitHub Actions

The repository includes a GitHub Actions workflow (`.github/workflows/ci.yml`) that:

- Runs on push/PR to main/master/develop branches
- Tests against multiple Python versions (3.8, 3.9, 3.10, 3.11)
- Generates HTML test reports
- Uploads reports as artifacts

### Manual Trigger

You can also trigger the workflow manually from the GitHub Actions tab.

## 📊 Test Coverage

### Current Test Coverage

- ✅ **GET /users** - List users with pagination
- ✅ **GET /users/:id** - Single user retrieval
- ✅ **POST /users** - Create user
- ✅ **PUT /users/:id** - Update user
- ✅ **PATCH /users/:id** - Partial update
- ✅ **DELETE /users/:id** - Delete user
- ✅ **404 Error Handling** - Non-existent resources
- ✅ **Schema Validation** - Response structure and types
- ✅ **Data Validation** - Field values and formats

### Test Statistics

- **Total Test Files**: 4
- **Test Categories**: Functional, Schema, Negative
- **Parametrized Tests**: Multiple scenarios per endpoint

## 📝 Best Practices

1. **Always use the API client** - Don't make direct requests
2. **Use fixtures** - Reuse API client and test data
3. **Clear assertions** - Include descriptive error messages
4. **Parametrize when possible** - Test multiple scenarios efficiently
5. **Separate concerns** - Keep test data separate from test logic
6. **Log failures** - Request/response logging helps debugging

## 🤝 Contributing

1. Follow existing test structure and naming conventions
2. Add appropriate assertions and error messages
3. Update documentation for new test scenarios
4. Ensure tests pass before submitting PR

## 📄 License

See [LICENSE](LICENSE) file for details.

## 🔗 Resources

- [ReqRes API Documentation](https://reqres.in)
- [Pytest Documentation](https://docs.pytest.org/)
- [Requests Documentation](https://docs.python-requests.org/)

## ⚠️ Troubleshooting

### API Returns 403 Forbidden

If you encounter 403 errors when running tests, this is **NOT an error with your test framework**. The external API (reqres.in) is blocking requests, likely due to:

- **Cloudflare Protection**: The API uses Cloudflare which blocks automated requests
- **Rate Limiting**: ReqRes API may have rate limits for automated requests
- **IP Blocking**: Your IP may have been temporarily blocked

**Solution: Use Mock API (Recommended)**
```bash
# Run tests with mock API - always works!
make test-mock
# OR
USE_MOCK_API=1 pytest tests/ -v
```

The project includes a **MockAPIClient** that simulates the API responses, allowing all tests to pass regardless of API availability. This is the recommended approach for:
- ✅ Continuous Integration
- ✅ Local development
- ✅ Demonstrating test framework capabilities
- ✅ Reliable, fast test execution

**Alternative Solutions**:
- Wait a few minutes and retry the real API
- Check [ReqRes API status](https://reqres.in) directly in a browser
- The test framework is working correctly - it's properly detecting and logging the 403 responses

### Test Framework Verification

Even if the API returns errors, you can verify the test framework is working by:
- ✅ All 37 tests were discovered and executed
- ✅ Request/response logging is working (visible in test output)
- ✅ HTML report was generated at `reports/report.html`
- ✅ JSON report was generated at `reports/report.json`
- ✅ Use `make view-report` to see a formatted summary
- ✅ Proper error handling and assertions are functioning

### Viewing Test Reports

The project generates two types of reports:

1. **HTML Report** (`reports/report.html`): Visual report (may have rendering issues with pytest-html 4.1.1)
2. **JSON Report** (`reports/report.json`): Machine-readable report with all test details

To view a formatted summary:
```bash
make view-report
# OR
python3 scripts/view_report.py
```

This will show:
- Test summary (total, passed, failed, skipped)
- Duration information
- Details of failed tests
- List of passed tests

---

**Built with ❤️ for demonstrating professional API testing practices**

