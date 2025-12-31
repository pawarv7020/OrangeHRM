import pytest
from selenium import webdriver
from Utilities.readconfig import Readconfig

def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture(scope="class")
def driver_setup(request):
    browser = request.config.getoption("--browser")
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    elif browser == "edge":
        driver = webdriver.Edge()
    elif browser == "headless":
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--headless")
        driver = webdriver.Chrome(options=chrome_options)
    else:
        driver = webdriver.Chrome()
    Loginurl = Readconfig.read_orangeHRM_login_url()
    driver.get(Loginurl)
    driver.maximize_window()
    request.cls.driver = driver
    yield driver
    driver.quit()



