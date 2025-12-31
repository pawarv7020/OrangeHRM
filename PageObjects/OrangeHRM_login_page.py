from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class OrangeHRM_Login_Page_Class:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,5)

    text_username_xpath = "//input[@placeholder='Username']"
    text_password_xpath = "//input[@placeholder='Password']"
    click_login_button = "//button[@type='submit']"
    orangeHRM_logo_xpath = "//img[@alt='company-branding']"
    click_on_menu_button = "//span[@class='oxd-userdropdown-tab']"
    click_on_logout_button = "//a[normalize-space()='Logout']"
    click_forgot_password_link_xpath = "//p[@class='oxd-text oxd-text--p orangehrm-login-forgot-header']"
    text_forgot_password_username_xpath = "//input[@placeholder='Username']"
    click_on_reset_button_xpath = "//button[@type='submit']"
    text_forget_password_reset_sucessful_xpath = "//h6[@class='oxd-text oxd-text--h6 orangehrm-forgot-password-title']"





    def text_username(self,username):
        self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH,self.text_username_xpath)))
        self.driver.find_element(By.XPATH,self.text_username_xpath).clear()
        self.driver.find_element(By.XPATH,self.text_username_xpath).send_keys(username)

    def text_password(self,password):
        self.driver.find_element(By.XPATH, self.text_password_xpath).clear()
        self.driver.find_element(By.XPATH,self.text_password_xpath).send_keys(password)

    def login_button(self):
        self.driver.find_element(By.XPATH,self.click_login_button).click()

    def menu_button(self):
        self.driver.find_element(By.XPATH,self.click_on_menu_button).click()

    def logout_button(self):
        self.driver.find_element(By.XPATH,self.click_on_logout_button).click()

    def varify_login(self):
        try:
            self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH,self.click_on_menu_button)))
            return "login Pass"
        except:
            return "login Failed"


    def varify_logo(self):
        try:
            self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH,self.orangeHRM_logo_xpath)))
            return "logo is present"
        except:
            return "logo is not present"


    def forgot_password_link(self):
        self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH,self.click_forgot_password_link_xpath)))
        self.driver.find_element(By.XPATH,self.click_forgot_password_link_xpath).click()

    def forgot_password_username(self,username):
        self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH,self.text_forgot_password_username_xpath)))
        self.driver.find_element(By.XPATH,self.text_forgot_password_username_xpath).send_keys(username)

    def reset_button(self):
        self.driver.find_element(By.XPATH,self.click_on_reset_button_xpath).click()


    def varify_forget_password(self):
        try:
            self.wait.until(expected_conditions.visibility_of_element_located((By.XPATH,self.text_forget_password_reset_sucessful_xpath)))
            return "Reset Password Passed"
        except:
            return "Reset Password Failed"






