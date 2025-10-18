import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from utils.constants import Constants

@pytest.fixture(scope="class")
def setup(request):
    print("=============== launchApp ===============")
    options = Options()
    options.add_argument("--start-maximized")
    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(10)
    driver.get(Constants.APP_URL)
    lp = LoginPage(driver)
    request.cls.driver = driver
    request.cls.lp = lp
    yield
    print("=============== closeApp ===============")
    driver.quit()