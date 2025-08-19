from __future__ import annotations
import pytest
from src.utils.browser import create_driver
from src.utils.config import CONFIG
from src.utils.reporting import attach_artifacts_on_failure

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome|firefox")
    parser.addoption("--headless", action="store_true", help="Run headless")
    parser.addoption("--base-url", action="store", default=CONFIG.base_url, help="Base URL override")
    parser.addoption("--slow", action="store_true", help="Add small waits for demo stability")

@pytest.fixture
def base_url(request):
    return request.config.getoption("--base-url")

@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    drv = create_driver(browser=browser, headless=headless)
    yield drv
    try:
        attach_artifacts_on_failure(request, drv)
    finally:
        drv.quit()

@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
