import os
import pytest
from selenium import webdriver
from pathlib import Path

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if os.getenv('HEADLESS') == '1':
        options.add_argument('--headless=new')
    browser = webdriver.Chrome(options=options)
    browser.set_window_size(1440, 1000)
    yield browser
    browser.quit()

@pytest.fixture
def shop(driver):
    from pages.base_page import Shop
    return Shop(driver, os.getenv('OPENCART_URL', 'http://localhost/opencart/'))

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == 'call' and report.failed and 'driver' in item.funcargs:
        folder = Path('reports/screenshots')
        folder.mkdir(parents=True, exist_ok=True)
        item.funcargs['driver'].save_screenshot(str(folder / (item.name + '.png')))
