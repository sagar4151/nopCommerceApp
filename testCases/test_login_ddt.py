import time
from selenium.webdriver.support import expected_conditions as EC
from operator import truediv
import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from utilities.readProperties import ReadConfig
from utilities.customLogger import logGen
from utilities import XLUtils

from pageObjects.LoginPage import LoginPage

class Test_002_DDT_Login:
    baseURL = ReadConfig.getApplicationURL()
    path=".//TestData/LoginData.xlsx"
    logger=logGen.loggen()


    @pytest.mark.regression
    def test_login_ddt(self,setup):
        self.logger.info("************ Test_002_DDT_Login ***********")
        self.logger.info("************ Verifing Login DDT test ***********")
        self.driver=setup
        self.driver.get(self.baseURL)
        self.lp=LoginPage(self.driver)

        self.rows=XLUtils.getRowCount(self.path,'Sheet1')
        print("Number of rows in a Excel:",self.rows)

        lst_status=[]

        for r in range(2,self.rows+1):
            self.user=XLUtils.readData(self.path,'Sheet1',r,1)
            self.password = XLUtils.readData(self.path, 'Sheet1', r, 2)
            self.exp = XLUtils.readData(self.path, 'Sheet1', r, 3)

            self.lp.setUsername(self.user)
            self.lp.setPassword(self.password)
            self.lp.clickLogin()
            time.sleep(5)

            act_title=self.driver.title
            exp_title="Dashboard / nopCommerce administration"

            if act_title==exp_title:
                if self.exp=="Pass":
                    self.logger.info("******* Test is Passed **********")
                    self.lp.clickLogout()
                    lst_status.append("Pass")
                elif self.exp=="Fail":
                    self.logger.info("******* Test is Failed **********")
                    self.lp.clickLogout()
                    lst_status.append("Fail")
            elif act_title !=exp_title:
                if self.exp=="Pass":
                    self.logger.info("******* Test is Failed **********")
                    lst_status.append("Fail")
                elif self.exp=="Fail":
                    self.logger.info("******* Test is Pass **********")
                    lst_status.append("Pass")

        if "Fail" not in lst_status:
            self.logger.info("******* Login DDT Test Passed ****")
            self.driver.close
            assert True
        else:
            self.logger.info("******* Login DDT Test Failed ****")
            self.driver.close
            assert False

        self.logger.info("*********** End of Login DDT Test ***********")
        self.logger.info("*********** Completed Test_002_DDT_Login ***********")






