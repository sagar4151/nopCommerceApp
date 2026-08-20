import time
import pytest
from pageObjects.LoginPage import LoginPage
from pageObjects.AddCustomerPage import AddCustomer
from pageObjects.SearchCustomerPage import SearchCustomer
from utilities.readProperties import ReadConfig
from utilities.customLogger import logGen

class Test_SearchCustomerByEmail_004:
    baseURL=ReadConfig.getApplicationURL()
    username=ReadConfig.getUseremail()
    password=ReadConfig.getPassword()
    logger=logGen.loggen()


    @pytest.mark.regression
    def test_searchCustomerByEmail(self, setup):
        self.logger.info("*********** Test_SearchCustomerByEmail_004 *****************")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.lp = LoginPage(self.driver)  # created object for call LoginPage file from pageobjects
        self.lp.setUsername(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        time.sleep(4)
        self.logger.info("*********** Login Successful **************")

        self.logger.info("*********** Starting Search Customer By Email *****************")

        self.addcust = AddCustomer(self.driver)  # created object for call addCustomerPage file from pageobjects
        self.addcust.clickOnCustomersMenu()
        self.addcust.clickCustomersMenuItem()

        self.logger.info("****************** Searching Customer By Email ID **************")
        searchcust=SearchCustomer(self.driver)
        searchcust.setEmail("victoria_victoria@nopCommerce.com")
        searchcust.clickSearch()
        time.sleep(5)
        status=searchcust.searchCustomerByEmail("victoria_victoria@nopCommerce.com")
        assert True == status
        self.logger.info("*********** TC_SearchCustomerByEmail_004 Finished **************")
        self.driver.close();