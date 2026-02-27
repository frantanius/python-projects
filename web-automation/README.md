# Web Automation Project – Selenium with Python

This project demonstrates two different approaches to web automation using Selenium in Python. It serves as a learning resource to show the evolution from a basic, single-file script to a structured, scalable automation framework.

**Target website used for automation:**  
[https://automationintesting.com/selenium/testpage/](https://automationintesting.com/selenium/testpage/)

---

## 📌 Project Overview

The purpose of this project is to compare:

1. **A basic Selenium automation script**
2. **A scalable, maintainable automation framework**

This demonstrates the evolution from a beginner-level script to a professional automation structure suitable for real-world projects.

---

## 🏗️ Project Structure & Approaches

### 1️⃣ Simple Script Version (`automation.py`)

This version is a standalone Selenium script where the entire logic is placed in a single file.

**It includes:**
- WebDriver setup
- Page interactions (locating elements, filling forms, clicking)
- Assertions
- Browser teardown

**Suitable For:**
- Learning Selenium basics
- Quick experimentation
- Proof of concept automation

**Not Suitable For:**
- Regression test suites
- CI/CD integration
- Team collaboration
- Large-scale automation projects

### 2️⃣ Structured Test Framework Approach (Pytest + POM)

This version uses modern automation best practices, including **Pytest** and the **Page Object Model (POM)** design pattern. 

**Directory Structure:**
- `pages/`: Contains Page Object classes (`base_page.py`, `test_page.py`) which encapsulate all element locators and page interactions.
- `tests/`: Contains test scripts (`test_form.py`) that are clean and focused only on test logic and assertions.
- `conftest.py`: Used for Pytest fixture definitions (e.g., WebDriver setup and teardown).
- `pytest.ini`: Configuration file for Pytest.

**Benefits:**
- Better code reusability and maintainability
- Separation of concerns (Test logic vs Page interaction)
- Scalable for large projects
- Easy integration with CI/CD pipelines

---

## ⚙️ Setup & Installation

Before running the tests, make sure you have Python installed. Then, follow these steps:

1. **Clone the repository** (if you haven't already)
2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```
3. **Install the required dependencies:**
   ```bash
   pip install selenium pytest webdriver-manager
   ```

---

## ▶️ How to Run

### Running the Simple Script Version

To execute the standalone script, simply run:

```bash
python automation.py
```

### Running the Structured Framework (Pytest)

To execute the tests using the Pytest framework, run:

```bash
pytest 
```

You can also use additional flags, for example to see print statements or increase verbosity:
```bash
pytest -v 
```
