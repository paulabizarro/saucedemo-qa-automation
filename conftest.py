import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from data.test_data import TestData


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    # Desativa o pop-up do Chrome avisando sobre senhas vazadas no saucedemo
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    browser = webdriver.Chrome(options=options)
    browser.get(TestData.BASE_URL)
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura screenshot automaticamente e anexa ao relatório HTML se o teste falhar."""
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("reports/screenshots", exist_ok=True)
            screenshot_path = f"reports/screenshots/{item.name}.png"
            driver.save_screenshot(screenshot_path)
            pytest_html = item.config.pluginmanager.getplugin("html")
            if pytest_html:
                extras.append(pytest_html.extras.image(screenshot_path))
                report.extras = extras