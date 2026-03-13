# Configuration and Settings
BASE_URL = "https://www.saucedemo.com"
HEADLESS = False
BROWSER = "chromium"  # Options: chromium, firefox, webkit

# Test Users
VALID_USER = "standard_user"
VALID_PASSWORD = "secret_sauce"
LOCKED_USER = "locked_out_user"
PROBLEM_USER = "problem_user"

# Timeouts
TIMEOUT = 5000  # 5 seconds
NAVIGATION_TIMEOUT = 10000  # 10 seconds

# Log Configuration
LOG_LEVEL = "INFO"
LOG_FILE = "logs/test.log"
