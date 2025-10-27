from appium.webdriver.common.appiumby import AppiumBy


class Profile:
    def __init__(self, driver):
        self.driver = driver

    editprofilebtn = (AppiumBy.XPATH, "//android.widget.TextView[@text='Edit Profile']")
    selectgender = (AppiumBy.XPATH, "//android.widget.EditText[@text='Select Gender']")
    maleoption  = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='Male']")
    selectoccupation = (AppiumBy.XPATH, "//android.widget.EditText[@text='Select Occupation']")
    engineeeringoccupation = (AppiumBy.XPATH, "//android.widget.TextView[@text='Engineering']")
    addaddress = (AppiumBy.XPATH, "//android.widget.EditText[@text='Address']")
    addcity = (AppiumBy.XPATH, "//android.widget.EditText[@text='City']")
    addcountry = (AppiumBy.XPATH, "//android.widget.EditText[@text='Country']")
    addpostalcode = (AppiumBy.XPATH, "//android.widget.EditText[@text='Post Code']")
    savebtn = (AppiumBy.XPATH, "//android.widget.TextView[@text='SAVE']")



    def edit_profile_btn(self):
        return self.driver.find_element(*Profile.editprofilebtn)

    def select_gender(self):
        return self.driver.find_element(*Profile.selectgender)

    def male_option(self):
        return self.driver.find_element(*Profile.maleoption)

    def select_occupation(self):
        return self.driver.find_element(*Profile.selectoccupation)

    def engineering_option(self):
        return self.driver.find_element(*Profile.engineeeringoccupation)

    def add_address(self):
        return self.driver.find_element(*Profile.addaddress)

    def add_city(self):
        return self.driver.find_element(*Profile.addcity)

    def add_country(self):
        return self.driver.find_element(*Profile.addcountry)

    def add_postal_code(self):
        return self.driver.find_element(*Profile.addpostalcode)

    def save_btn(self):
        return self.driver.find_element(*Profile.savebtn)



