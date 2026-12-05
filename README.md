---

# Playwright Automation

Modern web automation test scripts built with Playwright and Python —
covering UI testing, API validation, and end-to-end scenarios.

## 📁 Repository Structure

playwright-automation/
├── tests/
│   ├── test_login.py
│   ├── test_api.py
│   └── test_end_to_end.py
├── pages/
│   └── login_page.py
├── conftest.py
└── README.md

## 🛠️ Tech Stack
- Python 3.x
- Playwright for Python
- PyTest
- Page Object Model (POM) Design Pattern

## ✅ Test Scenarios Covered
- Login and authentication testing
- REST API request and response validation
- End-to-end user journey testing
- Screenshot capture on failure
- Headless and headed browser execution

## ▶️ How to Run
```bash
pip install pytest playwright
playwright install
pytest tests/ -v
pytest tests/ -v --headed

👤 Author

Mallesh H R – Technical Lead, Infra & Automation Testing
📧 malleshmattie@gmail.com
🔗 LinkedIn
