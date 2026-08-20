from selenium import webdriver
import pytest
from pytest_metadata.plugin import metadata_key

@pytest.fixture()
def setup(browser):
    if browser=='chrome':
        driver = webdriver.Chrome()
        print("lunching Chrome Browser............")
    elif browser=='firefox':
        driver = webdriver.Firefox()
        print("lunching Firefox Browser............")
    else:
        driver = webdriver.Chrome()
    return driver

def pytest_addoption(parser):    #This will get the value from CLI/hooks
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):   #This will return the Browser value to setup method
    return request.config.getoption("--browser")

###############Pytest HTML Report ##################
# It is hook for adding environment info to HTML report

# older versions of pytest-html code
# def pytest_configure(config):
#     config._metadata['Project Name'] = 'nop Commerce'
#     config._metadata['module Name'] ='Customers'
#     config._metadata['Tester'] = 'Pavan'

def pytest_configure(config):
    config.stash[metadata_key]["Project Name"] = "nop Commerce"
    config.stash[metadata_key]["Module Name"] = "Customers"
    config.stash[metadata_key]["Tester"] = "Sagar"

# It is hook for delete/modify Environment info to HTML report

# older versions of pytest-html code
# @pytest.mark.optionalhook
# def pytest_metadata(metadata):
#     metadata.pop("JAVA_HOME",None)
#     metadata.pop("plugins", None)

@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)