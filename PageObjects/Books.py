from appium.webdriver.common.appiumby import AppiumBy


class Books:
    def __init__(self, driver):
        self.driver = driver

    booksbtn = (AppiumBy.XPATH, "//android.view.View[@content-desc='Bookshop']/android.view.ViewGroup")
    purchasebook1 = (AppiumBy.XPATH, "(//android.widget.TextView[@text='SHOP NOW'])[1]")
    purchasebook2 = (AppiumBy.XPATH, "(//android.widget.TextView[@text='SHOP NOW'])[2]")
    cartbtn = (AppiumBy.XPATH, "(//android.view.ViewGroup[@index='0']/android.view.ViewGroup[@index='1'])[3]")
    shippingaddress = (AppiumBy.XPATH, "(//android.widget.EditText[@text=' '])[1]")
    shippingaddresscheckbox = (AppiumBy.XPATH, "//android.widget.ScrollView/android.view.ViewGroup/android.view.ViewGroup[5]")
    shippingaddresssavebtn = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='SAVE']/android.view.ViewGroup")






    def books_btn(self):
        return self.driver.find_element(*Books.booksbtn)

    def purchase_book1(self):
        return self.driver.find_element(*Books.purchasebook1)

    def purchase_book2(self):
        return self.driver.find_element(*Books.purchasebook2)

    def cart_btn(self):
        return self.driver.find_element(*Books.cartbtn)


    def shipping_address(self):
        return self.driver.find_element(*Books.shippingaddress)

    def shipping_address_checkbox(self):
        return self.driver.find_element(*Books.shippingaddresscheckbox)

    def shipping_address_save_btn(self):
        return self.driver.find_element(*Books.shippingaddresssavebtn)


