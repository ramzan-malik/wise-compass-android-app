from appium.webdriver.common.appiumby import AppiumBy


class Support:
    def __init__(self, driver):
        self.driver = driver

    supportbtn = (AppiumBy.XPATH, "(//android.view.ViewGroup[@index='1'])[last()]")
    contactsuportbtn = (AppiumBy.XPATH, "//android.widget.TextView[@text='  CONTACT SUPPORT']")
    reportissuebtn = (AppiumBy.XPATH, "(//android.view.ViewGroup[@index='0']/android.widget.TextView[@index='1'])[1]")
    supporttickettype = (AppiumBy.XPATH, "//android.widget.EditText[@text='Ticket Subject']")
    selectothersoption = (AppiumBy.XPATH, "//android.widget.TextView[@text='Other']")
    supportenterdescription = (AppiumBy.XPATH, "//android.widget.EditText[@index='5']")
    supportuploadimagebtn = (AppiumBy.XPATH, "//android.view.ViewGroup[contains(@content-desc, 'Add Screenshot')]")
    supportcreateticketbtn = (AppiumBy.XPATH, "(//android.view.ViewGroup[@index='0']/android.view.ViewGroup[@index='0'])[last()-2]")


    def support_btn(self):
        return self.driver.find_element(*Support.supportbtn)

    def contact_support_btn(self):
        return self.driver.find_element(*Support.contactsuportbtn)

    def report_issue_btn(self):
        return self.driver.find_element(*Support.reportissuebtn)

    def support_ticket_type(self):
        return self.driver.find_element(*Support.supporttickettype)

    def select_other_option(self):
        return self.driver.find_element(*Support.selectothersoption)

    def support_enter_description(self):
        return self.driver.find_element(*Support.supportenterdescription)

    def support_upload_image_btn(self):
        return self.driver.find_element(*Support.supportuploadimagebtn)

    def support_create_ticket_btn(self):
        return self.driver.find_element(*Support.supportcreateticketbtn)


