from appium.webdriver.common.appiumby import AppiumBy


class Cards:
    def __init__(self, driver):
        self.driver = driver

    profilesettingsbtn = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='QA']/android.view.ViewGroup")
    selectcardsoption = (AppiumBy.XPATH, "//android.widget.TextView[@text='Cards']")
    addacard = (AppiumBy.XPATH, "//android.widget.TextView[@text='   ADD NEW CARD']")
    cardholdername = (AppiumBy.XPATH, "//android.widget.EditText[@text='Card holder name (optional)']")
    cardnumberdetails = (AppiumBy.XPATH, "//android.widget.EditText[@resource-id='com.wise.compass.beta:id/card_number_edit_text']")
    addcardexpiry = (AppiumBy.XPATH, "//android.widget.EditText[@resource-id='com.wise.compass.beta:id/expiry_date_edit_text']")
    addcardcvc = (AppiumBy.XPATH, "//android.widget.EditText[@resource-id='com.wise.compass.beta:id/cvc_edit_text']")
    deletebtn = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='DELETE']/android.view.ViewGroup")
    deletecomfirmbtn = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='OK']/android.view.ViewGroup")
    cardsave = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='Save']/android.view.ViewGroup")

    def profile_settings_btn(self):
        return self.driver.find_element(*Cards.profilesettingsbtn)

    def select_cards_btn(self):
        return self.driver.find_element(*Cards.selectcardsoption)

    def delete_btn(self):
        return self.driver.find_element(*Cards.deletebtn)

    def delete_confirm_btn(self):
        return self.driver.find_element(*Cards.delete_confirm_btn())

    def add_a_card(self):
        return self.driver.find_element(*Cards.addacard)

    def card_holder_name(self):
        return self.driver.find_element(*Cards.cardholdername)

    def card_number_details(self):
        return self.driver.find_element(*Cards.cardnumberdetails)

    def add_card_expiry(self):
        return self.driver.find_element(*Cards.addcardexpiry)


    def add_card_cvc(self):
        return self.driver.find_element(*Cards.addcardcvc)

    def card_save(self):
        return self.driver.find_element(*Cards.cardsave)


