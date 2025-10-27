from appium.webdriver.common.appiumby import AppiumBy


class Signup:
    def __init__(self, driver):
        self.driver = driver

    registernewuser = (AppiumBy.XPATH, "//android.widget.TextView[@text='New Here? REGISTER']")
    firstname = (AppiumBy.XPATH, "//android.widget.EditText[@text='First Name*']")
    lastname = (AppiumBy.XPATH, "//android.widget.EditText[@text='Last Name*']")
    emailuser = (AppiumBy.XPATH, "//android.widget.EditText[@text='Email*']")
    countrycode = (AppiumBy.XPATH, "//android.widget.TextView[@text='+92']")
    entercountryname = (AppiumBy.XPATH, "//android.widget.EditText[@resource-id='text-input-country-filter']")
    selectcountryname = (AppiumBy.XPATH, "//android.widget.TextView[@text='United Kingdom (+44)']")
    phonenumber = (AppiumBy.XPATH, "//android.widget.EditText[@text='Phone Number*']")

    checkbox1 = (AppiumBy.XPATH, "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[1]/android.view.ViewGroup[8]")
    checkbox2 = (AppiumBy.XPATH, "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[1]/android.view.ViewGroup[9]")
    signupcaptcha = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='I am human']/android.view.ViewGroup")




    def register_new_user(self):
        return self.driver.find_element(*Signup.registernewuser)

    def first_name(self):
        return self.driver.find_element(*Signup.firstname)

    def last_name(self):
        return self.driver.find_element(*Signup.lastname)

    def email_user(self):
        return self.driver.find_element(*Signup.emailuser)

    def country_code(self):
        return self.driver.find_element(*Signup.countrycode)

    def enter_country_name(self):
        return self.driver.find_element(*Signup.entercountryname)

    def select_country_name(self):
        return self.driver.find_element(*Signup.selectcountryname)
    def phone_number(self):
        return self.driver.find_element(*Signup.phonenumber)


    def checkbox_1(self):
        return self.driver.find_element(*Signup.checkbox1)

    def checkbox_2(self):
        return self.driver.find_element(*Signup.checkbox2)

    def signup_captcha(self):
        return self.driver.find_element(*Signup.signupcaptcha)
