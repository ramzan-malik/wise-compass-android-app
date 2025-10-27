from appium.webdriver.common.appiumby import AppiumBy



class Login:


    def __init__(self, driver):
        self.driver = driver

    username = (AppiumBy.XPATH, "//android.widget.EditText[@text='Your Username']")
    mypassword = (AppiumBy.XPATH, "//android.widget.EditText[@text='Your Password']")
    loginbtn = (AppiumBy.XPATH, "//android.widget.TextView[@text='LOGIN']")
    globalsearch = (AppiumBy.XPATH, "//android.widget.EditText[contains(@text,'Search')]")
    globalsearchbtn = (AppiumBy.XPATH, "//android.view.ViewGroup[@index='6']/android.view.ViewGroup[@index='3']")
    homebtn = (AppiumBy.XPATH, "//android.view.View[contains(@content-desc,'Home')]/android.view.ViewGroup")


    def user_name(self):
        return self.driver.find_element(*Login.username)

    def my_pasword(self):
        return self.driver.find_element(*Login.mypassword)

    def login_btn(self):
        return self.driver.find_element(*Login.loginbtn)

    def global_search(self):
        return self.driver.find_element(*Login.globalsearch)

    def global_search_btn(self):
        return self.driver.find_element(*Login.globalsearchbtn)


    def home_btn(self):
        return self.driver.find_element(*Login.homebtn)

