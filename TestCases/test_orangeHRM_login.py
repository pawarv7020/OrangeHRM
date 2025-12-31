import time

import pytest

from Utilities.readconfig import Readconfig
from Utilities.Logger import loggerClass
from TestCases.conftest import driver_setup
from PageObjects.OrangeHRM_login_page import OrangeHRM_Login_Page_Class


@pytest.mark.usefixtures("driver_setup")
class Test_OrangeHRM_LoginPage:
    driver = None
    login_url = Readconfig.read_orangeHRM_login_url()
    username = Readconfig.read_username()
    password = Readconfig.read_password()
    log = loggerClass.getLogger()



    def test_orangeHRM_title_001(self):
        self.log.info("test orangeHRM title 001 started")
        time.sleep(1)
        self.log.info("opening url" + self.login_url)
        self.log.info("Varifying Title")
        if self.driver.title == "OrangeHRM":
         self.log.info("title is"+self.driver.title)
         self.log.info("Test orangeHRM_title 001 passed")
         self.log.info("taking screenshot")
         self.driver.save_screenshot("D:\\pro\\OrangeHRM\\Screenshots\\OrangeHRMTitlePass.png")
         assert True
        else:
            self.log.info("Title is "+self.driver.title)
            self.log.info("Test orangeHRM_title 001 is failed")
            self.log.info("Taking screenshot")
            self.driver.save_screenshot("D:\\pro\\OrangeHRM\\Screenshots\\OrangeHRMTitleFailed.png")
            assert False
        self.log.info("Test orangeHRM title completed")

    def test_orangeHRM_Logo_002(self):
        self.log.info("Test orangeHRM Logo started")
        time.sleep(1)
        self.log.info("Varifying Logo")
        self.lp = OrangeHRM_Login_Page_Class(self.driver)
        if self.lp.varify_logo() == "logo is present":
            self.log.info("Logo is present")
            self.log.info("Test orangeHRM Logo is passed")
            self.log.info("Taking Screenshot")
            self.driver.save_screenshot("D:\\pro\\OrangeHRM\\Screenshots\\OrangeHRM_logo_passed.png")
            assert True
        else:
            self.log.info("Logo is not present")
            self.log.info("Test orangeHRM Logo is Failed")
            self.log.info("Taking Screenshot")
            self.driver.save_screenshot("D:\\pro\\OrangeHRM\\Screenshots\\OrangeHRM_logo_failed.png")
            assert False
        self.log.info("Test orangeHRM completed")


    def test_orangeHRM_login_003(self):
        self.log.info("Test orangeHRM login Started")
        time.sleep(1)
        self.lp = OrangeHRM_Login_Page_Class(self.driver)
        self.log.info("Entering username")
        self.lp.text_username(self.username)
        self.log.info("entering password")
        self.lp.text_password(self.password)
        self.log.info("Clicking on login button")
        self.lp.login_button()
        self.log.info("Varifying Login")
        if self.lp.varify_login() == "login Pass":
            self.log.info("Test orangeHRM login 003 passed")
            self.log.info("Taking Screenshot")
            self.driver.save_screenshot("D:\\pro\\OrangeHRM\\Screenshots\\OrangeHRM_Login_Passed.png")
            self.log.info("Clicking on menu button")
            self.lp.menu_button()
            self.log.info("clicking on logout button")
            self.lp.logout_button()
            assert True
        else:
            self.log.info("Test orangeHRM login Failed")
            self.log.info("Taking Screenshot")
            self.driver.save_screenshot("D:\\pro\\OrangeHRM\\Screenshots\\OrangeHRM_Login_Failed.png")
            assert False
        self.log.info("Test orangeHRM login completed")


    @pytest.mark.Smoke
    def test_orangeHRM_reset_password_004(self):
        self.log.info("Test orangeHRM rest password started")
        time.sleep(1)
        self.lp = OrangeHRM_Login_Page_Class(self.driver)
        self.log.info("clicking on forget your password link")
        self.lp.forgot_password_link()
        self.log.info("entering username")
        self.lp.forgot_password_username(self.username)
        self.log.info("clicking on reset button")
        self.lp.reset_button()
        self.log.info("Varifying reset password")
        if self.lp.varify_forget_password() == "Reset Password Passed":
           self.log.info("Test orangeHRM reset password passed")
           self.log.info("Taking Screenshot")
           self.driver.save_screenshot("D:\\pro\\OrangeHRM\\Screenshots\\OrangeHRM_reset_password_passed.png")
           assert True
        else:
            self.log.info("Test orangeHRM reset password failed")
            self.log.info("taking screenshot")
            self.driver.save_screenshot("D:\\pro\\OrangeHRM\\Screenshots\\OrangeHRM_reset_password_Failed.png")
            assert False
        self.log.info("Test orangeHRM reset password completed")



























