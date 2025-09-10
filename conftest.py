import pytest
from utils.driver_manger import get_selenium_driver

@pytest.fixture
def selenium_driver():
    driver = get_selenium_driver(headless=False)  # set True in CI
    yield driver
    driver.quit()
