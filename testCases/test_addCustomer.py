import pytest
import time
from pageObjects.LoginPage import LoginPage
from pageObjects.AddCustomerPage import AddCustomer
from utilities.readProperties import ReadConfig
from utilities.customLogger import logGen
import string
import random



class Test_003_AddCustomer:
    baseURL=ReadConfig.getApplicationURL()
    username=ReadConfig.getUseremail()
    password=ReadConfig.getPassword()
    logger=logGen.loggen()      #logger

#get details from config.ini file from configuration
    @pytest.mark.sanity

    def test_addCustomer(self,setup):
        self.logger.info("*********** Test_003_AddCustomer *****************")
        self.driver=setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()


        self.lp=LoginPage(self.driver)                    #created object for call LoginPage file from pageobjects
        self.lp.setUsername(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        time.sleep(4)
        self.logger.info("*********** Login Successful **************")

        self.logger.info("*********** Starting Add Customer Test *****************")

        self.addcust= AddCustomer(self.driver)     #created object for call addCustomerPage file from pageobjects
        self.addcust.clickOnCustomersMenu()

        self.addcust.clickCustomersMenuItem()
        print("Current URL:", self.driver.current_url)
        print("Page title:", self.driver.title)
        self.driver.save_screenshot("Reports/add_customer_debug.png")

        self.addcust.clickOnAddnew()

        self.logger.info("************* Provding Customer Info *************")

        self.email=random_generator() + "@gmail.com"
        self.addcust.setEmail(self.email)
        self.addcust.setPassword("test123")
        self.addcust.setCustomerRoles("Guests")
        self.addcust.setManagerOfVendor("Vendor 2")
        self.addcust.setGender("Male")
        self.addcust.setFirstName("Paven")
        self.addcust.setLastName("Kumar")
        self.addcust.setDob("7/05/1985")         #format :D/MM/YYYY
        self.addcust.setCompanyName("busyQA")
        self.addcust.setAdminContent("This is for Testing......")
        self.addcust.clickOnSave()

        self.logger.info("************ Saving Customer Info **************")

        self.logger.info("************ Add Customer Validation Started **************")

        self.msg=self.driver.find_element_by_tag_name("body").text

        print(self.msg)
        if 'customer has been added successfully.' in self.msg:
            assert True==True
            self.logger.info("************** Add Customer Test Passed ***********")
        else:
            self.driver.save_screenshot(".\\Screenshots\\" + "test_addCustomer_scr.png")   #screenshot
            self.logger.error("************* Add Customer Test Failed *************")
            assert True == False

        self.driver.close()
        self.logger.info("*********** Ending Test_003_AddCustomer Test **************")

def random_generator(size=8, chars=string.ascii_lowercase + string.digits):
    return ''.join(random.choice(chars) for x in range(size))






