import pytest
from pytest_bdd import scenarios, given, when, then
from pages.google_home_page import GoogleHomePage

# Link feature file
scenarios("../features/google_search.feature")

@given("I open Google homepage")
def open_home(driver):
    page = GoogleHomePage(driver)
    page.open()



