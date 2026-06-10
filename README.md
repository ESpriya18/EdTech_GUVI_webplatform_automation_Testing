# GUVI Automation Testing Framework

## Project Overview

This project is an automated testing framework developed for the GUVI EdTech platform using Selenium WebDriver, Python, Pytest, and the Page Object Model (POM) design pattern.

The framework validates core functionalities of the GUVI website including homepage verification, login functionality, and logout functionality while generating detailed execution reports and screenshots for failed test cases.

---

## Tech Stack

- Python 3.10
- Selenium WebDriver 4.44.0
- Pytest 9.0.3
- Allure Reports 2.16.0
- Page Object Model (POM)
- CSV Data-Driven Testing
- Logging Framework
- Screenshot Capture Utility

---

## Project Structure

```text
1_EdTech_GuviPlatform/
│
├── config/
│   └── config.json
│
├── pages/
│   ├── base_page.py
│   ├── home_page.py
│   ├── login_page.py
│   └── logout_page.py
│
├── tests/
│   ├── test_homepage.py
│   ├── test_login.py
│   └── test_logout.py
│
├── testdata/
│   └── login_data.csv
│
├── utilities/
│   ├── csv_reader.py
│   ├── logger.py
│   ├── screenshot.py
│   └── wait_utils.py
│
├── screenshots/
│
├── logs/
│   └── execution.log
│
├── reports/
│   └── allure-results/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Features Implemented

### Homepage Validation

- Verify URL
- Verify Page Title
- Verify Login Button Visibility
- Verify Signup Button Visibility
- Verify Signup Navigation
- Verify Menu Items Visibility
- Verify Dobby Assistant Presence

### Login Validation

- Valid Login Test
- Invalid Login Test
- Incorrect Credentials Validation

### Logout Validation

- Logout functionality structure implemented
- Execution skipped due to public site reCAPTCHA restrictions

### Framework Features

- Page Object Model Design Pattern
- Data Driven Testing using CSV
- Screenshot Capture on Failure
- Logging Support
- Allure Reporting
- Cross Browser Support
- Explicit Wait Utilities

---

## Test Cases Covered

| Test Case ID | Description | Status |
|-------------|-------------|---------|
| TC01 | Verify Homepage URL | Passed |
| TC02 | Verify Homepage Title | Passed |
| TC03 | Verify Login Button Visibility | Passed |
| TC04 | Verify Signup Button Visibility | Passed |
| TC05 | Verify Signup Navigation | Passed |
| TC06 | Verify Menu Items Visibility | Passed |
| TC07 | Verify Dobby Assistant Presence | Passed |
| TC08 | Verify Invalid Login | Passed |
| TC09 | Verify Invalid Credentials Message | Passed |
| TC10 | Verify Logout Functionality | Skipped (reCAPTCHA limitation) |

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to project directory:

```bash
cd 1_EdTech_GuviPlatform
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment:

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running Tests

Run all tests:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_homepage.py -v
```

Run login tests:

```bash
pytest tests/test_login.py -v
```

---

## Generate Allure Report

Execute tests:

```bash
pytest --alluredir=reports/allure-results
```

Generate report:

```bash
allure serve reports/allure-results
```

---

## Screenshot Capture

Screenshots are automatically captured when a test fails.

Location:

```text
screenshots/
```

---

## Logging

Execution logs are stored in:

```text
logs/execution.log
```

---

## Known Limitation

The GUVI public login page is protected by Google reCAPTCHA.

Because reCAPTCHA is designed to prevent automated access, successful login and logout validations cannot be fully automated in the public environment.

Therefore:

- Valid login test is marked as XFAIL
- Logout test is marked as SKIPPED

Invalid login scenarios continue to execute successfully.

---

## Future Enhancements

- Jenkins CI/CD Integration
- Docker Execution Support
- Parallel Execution using Pytest-xdist
- GitHub Actions Pipeline
- Excel Data-Driven Testing
- API Testing Integration
- BrowserStack Cross-Browser Execution

---

## Author

**Shunmugapriya E**

Automation Testing Framework developed using Selenium, Python, Pytest, and Page Object Model (POM).