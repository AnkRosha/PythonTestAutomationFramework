from utils.driver_manger import get_selenium_driver
def test_open_google(selenium_driver):
    driver = selenium_driver
    driver.get("https://www.atronous.ai")
   # driver.quit();