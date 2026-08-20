import time
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AddCustomer():
    # Add Customer page
    #lnkCustomers_menu_xpath="//a[@href='#']//span[contains(text(),'Customers')]"  #//a[@href='#']//p[contains(text(),'Customers')]
    lnkCustomers_menu_xpath = "//a[@href='#']//p[contains(text(),'Customers')]"
    #lnkCustomers_menuitem_xpath="//span[@class='menu-item-title'][contains(text(),'Customers')]"  #//a[@href='/Admin/Customer/List']//p[contains(text(),'Customers')]
    lnkCustomers_menuitem_xpath = "//a[@href='/Admin/Customer/List']//p[contains(text(),'Customers')]"
    #btnAddnew_xpath= "//a[@class='btn bg-blue']"   #//a[@class='btn btn-primary']
    btnAddnew_xpath = "//a[contains(@class,'bg-blue')]"
    txtEmail_xpath="// input[ @ id = 'Email']"
    txtPassword_xpath="// input[ @ id = 'Password']"
    txtFirstName_xpath="//input[@id='FirstName']"
    txtLastName_xpath="//input[@id='LastName']"
    rdMalegender_id="Gender_Male"
    rdFemalegender_id = "Gender_Female"
    txtDob_xpath="//input[@id='DateOfBirth']"
    txtCompanyName_xpath="//input[@id='Company']"
    txtCustomerRoles_xpath="//div[@class='k-multiselect-wrap k-floatwrap']"
    lstitemAdministrators_xpath="//li[contains(text(),'Administrators')]"
    lstitemRegistered_xpath="//li[contains(text(),'Registered')]"
    lstitemGuests_xpath="//li[contains(text(),'Guests')]"
    lstitemVendors_xpath = "//li[contains(text(),'Vendors')]"
    drpmgrOfVender_xpath="//*[@id='VenderId']"
    txtAdminContent_xpath="//textarea[@id='AdminComment']"
    btnSave_xpath="//button[@name='save']"

    def __init__(self,driver):                     #constructor to call below action menthods
        self.driver=driver

#below actions methods are call the above locators
    def clickOnCustomersMenu(self):
        self.driver.find_element(By.XPATH,self.lnkCustomers_menu_xpath).click()

    def clickCustomersMenuItem(self):
        self.driver.find_element(By.XPATH,self.lnkCustomers_menuitem_xpath).click()

    def clickOnAddnew(self):
        self.driver.find_element(By.XPATH,self.btnAddnew_xpath).click()

    def setEmail(self,email):
        self.driver.find_element(By.XPATH,self.txtEmail_xpath).send_keys(email)

    def setPassword(self,password):
        self.driver.find_element(By.XPATH,self.txtPassword_xpath).send_keys(password)

    def setCustomerRoles(self,role):
        self.driver.find_element(By.XPATH,self.txtCustomerRoles_xpath).click()
        time.sleep(3)
        if role == 'Registered':
            self.listitem=self.driver.find_element(By.XPATH,self.lstitemRegistered_xpath)
        elif role =='Administrators':
            self.listitem=self.driver.find_element(By.XPATH,self.lstitemAdministrators_xpath)
        elif role=='Guests':
            #Here user can be Registered or Guests , only one
            time.sleep(3)
            self.driver.find_element("//*[id='SelectedCustomerRoleIds_taglist']/li/span[2]").click()
            self.listitem=self.driver.find_element(By.XPATH,self.lstitemGuests_xpath)
        elif role=='Registered':
            self.listitem=self.driver.find_element(By.XPATH,self.lstitemRegistered_xpath)
        elif role == 'Vendors':
            self.listitem=self.driver.find_element(By.XPATH,self.lstitemVendors_xpath)
        else:
            self.listitem=self.driver.find_element(By.XPATH,self.lstitemGuests_xpath)
        time.sleep(3)
        #self.listitem.click()   //This will not work here so we tried below alternet method from java script
        self.driver.execute_script("arguments[0].click();",self.listitem)

    def setManagerOfVendor(self,value):
        drp=Select(self.driver.find_element(By.XPATH,self.drpmgrOfVender_xpath))
        drp.select_by_visible_text(value)

    def setGender(self,gender):
        if gender == 'Male':
            self.driver.find_element(By.ID,self.rdMalegender_id).click()
        elif gender =='Female':
            self.driver.find_element(By.ID,self.rdFemalegender_id).click()
        else:
            self.driver.find_element(By.ID,self.rdMalegender_id).click()

    def setFirstName(self,fname):
        self.driver.find_element(By.XPATH,self.txtFirstName_xpath).send_keys(fname)

    def setLastName(self,lname):
        self.driver.find_element(By.XPATH,self.txtLastName_xpath).send_keys(lname)

    def setDob(self,dob):
        self.driver.find_element(By.XPATH,self.txtDob_xpath).send_keys(dob)

    def setCompanyName(self,comname):
        self.driver.find_element(By.XPATH,self.txtCompanyName_xpath).send_keys(comname)

    def setAdminContent(self,content):
        self.driver.find_element(By.XPATH,self.txtAdminContent_xpath).send_keys(content)

    def clickOnSave(self):
        self.driver.find_element(By.XPATH,self.btnSave_xpath).click()





