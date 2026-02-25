# API Automation Suite – Product Management

## 📌 Overview

This project contains automated API tests for the Product Management module of the Example Store API.

## ⚙️ Tech Stack

* Python
* PyTest
* Requests

## 🚀 Setup Instructions

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment variables (optional)

```bash
export BASE_URL=https://api.example-store.com/v1
export API_KEY=qa-test-2026
```

### 3. Run tests

```bash
pytest -v
```

## ✅ Test Coverage

* Positive E2E flow (create + retrieve product)
* Validation negative scenarios
* Schema validation
* Data type integrity checks

## 🗄️ Database Verification

Example SQL:

```sql
SELECT stock_quantity FROM products WHERE id = '<product_id>';
```
 Run Tests with Allure
pytest --alluredir=allure-results
✅ Generate Allure Report
allure serve allure-results

👉 This will open a browser with a beautiful dashboard showing:

Pass/fail trends

Steps

Attachments

Test history

Severity breakdown