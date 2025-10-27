from appium.webdriver.common.appiumby import AppiumBy


class Course:
    def __init__(self, driver):
        self.driver = driver

    librarybtn = (AppiumBy.XPATH, "//android.view.View[@content-desc='Digishop']/android.view.ViewGroup")
    coursepurchase1 = (AppiumBy.XPATH, "(//android.view.ViewGroup[@content-desc='BUY NOW'])[1]")
    coursepurchase2 = (AppiumBy.XPATH, "(//android.view.ViewGroup[@content-desc='BUY NOW'])[1]/android.view.ViewGroup")
    addtocartbtn = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='ADD TO CART']/android.view.ViewGroup")
    proceedtocheckoutbtn = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='PROCEED']/android.view.ViewGroup")
    completepurchasebtn = (AppiumBy.XPATH, "//android.widget.TextView[@text='COMPLETE PAYMENT']")



    def library_btn(self):
        return self.driver.find_element(*Course.librarybtn)

    def course_purchase1(self):
        return self.driver.find_element(*Course.coursepurchase1)

    def course_purchase2(self):
        return self.driver.find_element(*Course.coursepurchase2)

    def add_to_cart_btn(self):
        return self.driver.find_element(*Course.addtocartbtn)

    def proceed_to_checkout_btn(self):
        return self.driver.find_element(*Course.proceedtocheckoutbtn)

    def complete_purchase_btn(self):
        return self.driver.find_element(*Course.completepurchasebtn)

