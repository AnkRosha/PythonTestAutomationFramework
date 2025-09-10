import pytest
from utils.driver_manger import get_selenium_driver

@pytest.fixture
def driver():
    driver = get_selenium_driver()
    yield driver
    driver.quit()
