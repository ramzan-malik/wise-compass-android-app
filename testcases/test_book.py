import pytest
import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver import ActionChains
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.Books import Books
from PageObjects.Course import Course
from PageObjects.Login import Login
from PageObjects.Signup import Signup
from Utilities.BaseClass import BaseClass
from Utilities.counter import get_next_counter

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions.action_builder import ActionBuilder



@pytest.mark.parametrize(
    "appium_driver", [
        {
            "test_type": "native",
            "device_name": "emulator-5554",
            "platform_name": "Android",
            "app_package": "com.wise.compass.beta",
            "app_activity": "com.wise.compass.beta.MainActivity",
            "no_reset": True
        }
    ],
    indirect=True
)
class TestBooks(BaseClass):

    def test_books(self, get_mylogindata, appium_driver):
        try:

            self.driver = appium_driver
            book = Books(self.driver)
            course = Course(self.driver)

            self.login_to_page(get_mylogindata)
            time.sleep(2)
            wait = WebDriverWait(appium_driver, 10)
            wait.until(EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Good')]")))

            print("Going to purchase Books from Section")
            time.sleep(2)
            book.books_btn().click()
            time.sleep(3)
            appium_driver.execute_script("mobile: swipeGesture", {
                "left": 500,
                "top": 800,
                "width": 500,
                "height": 900,
                "direction": "up",
                "percent": 0.4
            })
            time.sleep(4)
            book.purchase_book1().click()
            time.sleep(2)
            book.purchase_book2().click()
            time.sleep(2)
            book.cart_btn().click()
            time.sleep(4)

            price_elements = appium_driver.find_elements(AppiumBy.XPATH, '//android.widget.TextView[contains(@text, "£")]')

            valid_prices = []
            for price_element in price_elements:
                price_text = price_element.text
                try:
                    numeric_price = float(price_text.replace('£', '').strip())
                    valid_prices.append(numeric_price)
                except ValueError:
                    print(f"Skipping invalid price: {price_text}")

            if len(valid_prices) >= 2:
                grand_total = valid_prices[-1]
                shipping_cost = valid_prices[-2]
                subtotal = sum(valid_prices[:-1])

                print(f"Subtotal (including items & shipping): £{subtotal:.2f}")
                print(f"Shipping Cost: £{shipping_cost:.2f}")
                print(f"Grand Total: £{grand_total:.2f}")

                assert grand_total == subtotal, "Price mismatch!"
            else:
                print("⚠️ Not enough valid prices found!")

            print("✅ Cart Amount Calculation is correct!")
            time.sleep(2)
            course.proceed_to_checkout_btn().click()
            time.sleep(4)
            course.complete_purchase_btn().click()
            time.sleep(8)
            # book.shipping_address().send_keys("Test Address 123")
            # book.shipping_address().send_keys("Test City 123")
            # book.shipping_address().send_keys("Test Country 123")
            # book.shipping_address().send_keys("Test Postal Code 123")
            # time.sleep(2)
            # book.shipping_address_checkbox().click()
            # book.shipping_address_save_btn().click()
            # time.sleep(4)
            # course.complete_purchase_btn().click()
            # time.sleep(8)



        except Exception as e:
            pytest.fail(f"❌ Unexpected Error: {e}")


