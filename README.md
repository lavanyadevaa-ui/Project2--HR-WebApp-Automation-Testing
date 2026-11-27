# OrangeHRM Automation Testing Framework

This project automates the testing of the OrangeHRM web application using Selenium WebDriver, Python, PyTest, and the Page Object Model (POM) design pattern. It validates key HR functionalities through automated end-to-end test scenarios.

## Table of Contents

- Introduction
- Features
- Prerequisites
- Installation
- Configuration
- How to Run Tests
- Project Structure
- Technologies Used
- Conclusion
- Contact

---

## Introduction

The framework is designed to automate and validate critical OrangeHRM workflows. It follows industry-standard automation practices such as POM, Data-Driven Testing, Logging, Screenshot Capture, and HTML Reporting.

**Application Under Test:**  
https://opensource-demo.orangehrmlive.com

---

## Features

- Login validation (valid & invalid credentials)
- URL accessibility verification
- Login page field validation
- Dashboard menu validation
- User creation and search
- Forgot password functionality
- My Info module validation
- Leave assignment validation
- Claim request validation
- Data-driven testing using Excel
- HTML reporting and screenshots

---

## Prerequisites

- Python 3.10+
- Google Chrome
- pip
- Git

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/OrangeHRM_Automation.git
cd OrangeHRM_Automation
```

Create and activate virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Configuration

Update the configuration values as needed:

```python
BASE_URL = "https://opensource-demo.orangehrmlive.com"
BROWSER = "chrome"
TIMEOUT = 10
```

Test data files are stored in:

```text
test_data/
```

---

## How to Run Tests

Run all tests:

```bash
pytest -v
```

Run specific test file:

```bash
pytest tests/test_login.py -v
```

Generate HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

---

## Project Structure

```text
OrangeHRM_Automation/
│
├── pages/
├── tests/
├── test_data/
├── utilities/
├── reports/
├── screenshots/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Technologies Used

- Python
- Selenium WebDriver
- PyTest
- OpenPyXL
- PyTest HTML
- WebDriver Manager
- Git & GitHub

---

## Test Cases Covered

- TC-01 Login Validation
- TC-02 URL Accessibility
- TC-03 Login Fields Verification
- TC-04 Main Menu Validation
- TC-05 Create User
- TC-06 Search User
- TC-07 Forgot Password
- TC-08 My Info Validation
- TC-09 Assign Leave
- TC-10 Claim Request

---

## Conclusion

This project demonstrates a scalable Selenium automation framework built using Python, PyTest, and POM architecture. It automates 10 core OrangeHRM business scenarios while incorporating Data-Driven Testing, Reporting, Logging, Screenshot Capture, and Exception Handling principles.

The framework is maintainable, reusable, and can be further extended with CI/CD integration, Selenium Grid, Docker, and Allure Reporting.

---

## Contact

**Name:** Lavanya PM

**GitHub:** https://github.com/lavanyadevaa-ui/

**Email:** lavanyadevaa@gmail.com
