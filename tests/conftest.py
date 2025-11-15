import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import os
from datetime import datetime

@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()

# Capture screenshot on failure
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            # Create screenshots folder
            screenshots_dir = "screenshots"
            os.makedirs(screenshots_dir, exist_ok=True)

            # File name: testname_timestamp.png
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"{report.nodeid.replace('::', '_')}_{timestamp}.png"
            file_path = os.path.join(screenshots_dir, file_name)

            driver.save_screenshot(file_path)
            print(f"\n📸 Screenshot saved to: {file_path}")