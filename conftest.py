
import os
import pytest
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver(request):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")

    browser = webdriver.Chrome(options=options)

    # Attach browser to the current Pytest test
    request.node.driver = browser

    yield browser

    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        os.makedirs("screenshots", exist_ok=True)

        browser = getattr(item, "driver", None)

        if browser:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{item.name}_{timestamp}.png"

            browser.save_screenshot(
                os.path.join("screenshots", filename)
            )

            print(f"Failure screenshot saved: {filename}")
        else:
            print(f"Test failed: {item.name}. No browser available.")
