# Quick Reference Guide

## Environment Setup

### Initial Setup
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment (Windows)
.venv\Scripts\activate

# Activate virtual environment (macOS/Linux)
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install
```

## Running Tests

### Basic Commands
```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_login.py

# Run specific test class
pytest tests/test_login.py::TestLogin

# Run specific test case
pytest tests/test_login.py::TestLogin::test_valid_login
```

### Advanced Commands
```bash
# Run tests and show print statements
pytest -s

# Run tests and stop on first failure
pytest -x

# Run tests and show last 10 failures
pytest --lf

# Run tests with HTML report
pytest --html=reports/report.html --self-contained-html

# Run tests with detailed logging
pytest --log-cli-level=INFO

# Run tests with specific marker
pytest -m "smoke"

# Run tests in parallel (install pytest-xdist first)
pip install pytest-xdist
pytest -n auto
```

## Configuration

### Change Browser Type
Edit `config/settings.py`:
```python
BROWSER = "chromium"  # Options: chromium, firefox, webkit
```

### Change to Headed Mode (see browser)
Edit `config/settings.py`:
```python
HEADLESS = False
```

### Adjust Timeouts
Edit `config/settings.py`:
```python
TIMEOUT = 10000  # 10 seconds
NAVIGATION_TIMEOUT = 20000  # 20 seconds
```

## Viewing Reports
```bash
# Windows
start reports/report.html

# macOS
open reports/report.html

# Linux
xdg-open reports/report.html
```

## Project Structure Navigation
```bash
# View all tests
ls tests/test_*.py

# View all page objects
ls pages/*_page.py

# View logs
cat logs/test.log

# View reports
ls reports/
```

## Useful Tips

### Install Additional Packages
```bash
# Install pytest-xdist for parallel execution
pip install pytest-xdist

# Install pytest-cov for code coverage
pip install pytest-cov

# Generate coverage report
pytest --cov=. --cov-report=html
```

### Clear Cache
```bash
# Remove pytest cache
rm -rf .pytest_cache

# Remove Python cache
find . -type d -name __pycache__ -exec rm -r {} +

# Clear test logs
rm logs/test.log
```

### Update Dependencies
```bash
# Update pip
python -m pip install --upgrade pip

# Upgrade all packages
pip install --upgrade -r requirements.txt

# Generate new requirements.txt
pip freeze > requirements.txt
```

## Debugging

### Add Breakpoint in Test
```python
import pdb

def test_something(page):
    pdb.set_trace()  # Execution will pause here
    # Your code
```

### Run Test with Debugger
```bash
pytest -s tests/test_login.py::TestLogin::test_valid_login
```

### View Detailed Error Messages
```bash
pytest -vv tests/test_login.py
```

### Slow Down Test Execution
Edit `config/settings.py`:
```python
TIMEOUT = 10000  # Increase timeout
```

Or modify test:
```python
import time
def test_something(page):
    time.sleep(2)  # 2 second delay
    # Your code
```

## Common Questions

### Q: How do I add a new test?
A: Create new file in `tests/` following pattern `test_*.py` and use existing tests as reference.

### Q: How do I add a new page object?
A: Create new file in `pages/` following pattern `*_page.py`, inherit from `BasePage`, and add locators and methods.

### Q: How do I view test logs?
A: Check `logs/test.log` file or run with `pytest -s` to see console output.

### Q: How do I run tests in different browsers?
A: Edit `BROWSER` setting in `config/settings.py` and run pytest.

### Q: How do I disable headless mode?
A: Set `HEADLESS = False` in `config/settings.py`.

## Quick Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Playwright browsers installed (`playwright install`)
- [ ] Tests running successfully (`pytest`)
- [ ] HTML reports generating (`reports/report.html`)
- [ ] Logs being created (`logs/test.log`)

---

For detailed documentation, see README.md
