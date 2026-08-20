import time
from selenium.webdriver.support import expected_conditions as EC
from operator import truediv
import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from utilities.readProperties import ReadConfig
from utilities.customLogger import logGen

from pageObjects.LoginPage import LoginPage

class Test_001_Login:
    baseURL = ReadConfig.getApplicationURL()
    username= ReadConfig.getUseremail()
    password= ReadConfig.getPassword()

    logger=logGen.loggen()


    @pytest.mark.regression

    def test_homePageTitle(self,setup):

        self.logger.info("************ Test_001_Login ***********")
        self.logger.info("************ Verifing Home Page Title ***********")
        self.driver = setup
        self.driver.get(self.baseURL)
        act_title=self.driver.title
        print("Login Page Title:",act_title)
        if act_title=="nopCommerce demo store. Login":
            assert True
            self.driver.close()
            self.logger.info("************ Home Page Title Test is passed ***********")
        else:
            self.driver.save_screenshot(".\\Screenshots\\"+"test_homePageTitle.png")
            self.driver.close()
            self.logger.error("************ Home Page Title Test is failed ***********")
            assert False

    @pytest.mark.sanity
    @pytest.mark.regression

    def test_login(self,setup):
        self.logger.info("************ Verifing Login test ***********")
        self.driver=setup
        self.driver.get(self.baseURL)
        self.lp=LoginPage(self.driver)
        self.lp.setUsername(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        WebDriverWait(self.driver, 10).until(
            EC.title_contains("Dashboard / nopCommerce administration")
        )
        act_title = self.driver.title
        print("Home Page Title:", act_title)
        if act_title == "Dashboard / nopCommerce administration":
            assert True
            self.logger.info("************ Login Test is passed ***********")
            self.driver.close()
        else:
            self.driver.save_screenshot(".\\Screenshots\\" + "test_login.png")
            self.driver.close()
            self.logger.error("************ Login Test is failed ***********")
            assert False

