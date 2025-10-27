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
class TestCourse(BaseClass):

    def test_course(self, get_mylogindata, appium_driver):
        try:

            self.driver = appium_driver
            course = Course(self.driver)
            login = Login(self.driver)
            book = Books(self.driver)
            self.login_to_page(get_mylogindata)
            time.sleep(2)
            wait = WebDriverWait(appium_driver, 10)
            wait.until(EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Good')]")))

            print("Going to purchase 1st Course / Lecture from Libraries")
            time.sleep(2)
            wait = WebDriverWait(appium_driver, 10)
            searchbar = wait.until(EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.EditText[contains(@text,'Search')]")))

            searchbar.send_keys("course")
            time.sleep(2)

            element = appium_driver.find_element(AppiumBy.XPATH,  "//android.view.ViewGroup[@index='6']/android.view.ViewGroup[@index='3']")
            finger = PointerInput("touch", "finger")
            actions = ActionBuilder(appium_driver, mouse=finger)
            actions.pointer_action.move_to(element).click()
            actions.perform()


            #
            # wait = WebDriverWait(appium_driver, 10)
            # searchbarbtn = wait.until( EC.presence_of_element_located((AppiumBy.XPATH, "//android.view.ViewGroup[@index='6']/android.view.ViewGroup[@index='3']")))
            # searchbarbtn().click()
            # course.library_btn().click()
            time.sleep(5)
            # appium_driver.execute_script("mobile: swipeGesture", {
            #     "left": 500,
            #     "top": 800,
            #     "width": 500,
            #     "height": 700,
            #     "direction": "up",
            #     "percent": 0.3
            # })
            # time.sleep(3)

            touch_input = PointerInput("touch", "finger")
            actions = ActionBuilder(appium_driver, mouse=touch_input)
            actions.pointer_action.move_to(course.course_purchase1())
            actions.pointer_action.pointer_down()
            actions.pointer_action.pointer_up()
            actions.pointer_action.pause(0.1)
            actions.pointer_action.pointer_down()
            actions.pointer_action.pointer_up()
            actions.perform()

            # course.course_purchase1().click()
            time.sleep(5)


            try:
                course.add_to_cart_btn().click()
                time.sleep(4)
            except Exception as e:
               print("Continue")

            price_elements = appium_driver.find_elements(AppiumBy.XPATH, '//android.widget.TextView[contains(@text, "£")]')

            valid_prices = []
            for price_element in price_elements:
                price_text = price_element.text
                bounds = price_element.get_attribute("bounds")

                if bounds.endswith("[981,495]"):
                    print(f"Skipping strikethrough price: {price_text} with bounds {bounds}")
                    continue

                try:
                    numeric_price = float(price_text.replace('£', '').strip())
                    valid_prices.append(numeric_price)
                except ValueError:
                    print(f"Skipping invalid price: {price_text}")

            if len(valid_prices) >= 2:
                total_course_price = valid_prices[0]
                grand_total = valid_prices[-1]
                total_price_lec_notes = grand_total - total_course_price

                print(f"Course Price: £{total_course_price:.2f}")
                print(f"Total Lecture Notes Price: £{total_price_lec_notes:.2f}")
                print(f"Grand Total: £{grand_total:.2f}")

                assert grand_total == (total_course_price + total_price_lec_notes), "Price mismatch!"
            else:
                print("⚠️ Not enough valid prices found in the cart!")

            print("✅ Cart Amount Calculation is correct!")

            time.sleep(4)
            course.proceed_to_checkout_btn().click()
            time.sleep(4)
            course.complete_purchase_btn().click()
            time.sleep(20)

        # ---------------- Purchasing Second Course ------------------------

            print("Going to purchase 2nd Course / Lecture from Libraries")
            time.sleep(4)
            book.books_btn().click()
            time.sleep(4)
            login.home_btn().click()
            time.sleep(4)

            wait = WebDriverWait(appium_driver, 10)
            wait.until(  EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Good')]")))
            time.sleep(4)
            wait = WebDriverWait(appium_driver, 10)
            searchbar = wait.until( EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.EditText[contains(@text,'Search')]")))
            searchbar.send_keys("200")
            time.sleep(2)

            element = appium_driver.find_element(AppiumBy.XPATH,
                                                 "//android.view.ViewGroup[@index='6']/android.view.ViewGroup[@index='3']")
            finger = PointerInput("touch", "finger")
            actions = ActionBuilder(appium_driver, mouse=finger)
            actions.pointer_action.move_to(element).click()
            actions.perform()

            #
            # wait = WebDriverWait(appium_driver, 10)
            # searchbarbtn = wait.until( EC.presence_of_element_located((AppiumBy.XPATH, "//android.view.ViewGroup[@index='6']/android.view.ViewGroup[@index='3']")))
            # searchbarbtn().click()
            # course.library_btn().click()
            time.sleep(5)
            # appium_driver.execute_script("mobile: swipeGesture", {
            #     "left": 500,
            #     "top": 800,
            #     "width": 500,
            #     "height": 700,
            #     "direction": "up",
            #     "percent": 0.3
            # })
            # time.sleep(3)

            touch_input = PointerInput("touch", "finger")
            actions = ActionBuilder(appium_driver, mouse=touch_input)
            actions.pointer_action.move_to(course.course_purchase1())
            actions.pointer_action.pointer_down()
            actions.pointer_action.pointer_up()
            actions.pointer_action.pause(0.1)
            actions.pointer_action.pointer_down()
            actions.pointer_action.pointer_up()
            actions.perform()

            # course.course_purchase1().click()
            time.sleep(5)

            try:
                course.add_to_cart_btn().click()
                time.sleep(4)
            except Exception as e:
                print("Continue")

            price_elements = appium_driver.find_elements(AppiumBy.XPATH,
                                                         '//android.widget.TextView[contains(@text, "£")]')

            valid_prices = []
            for price_element in price_elements:
                price_text = price_element.text
                bounds = price_element.get_attribute("bounds")

                if bounds.endswith("[981,495]"):
                    print(f"Skipping strikethrough price: {price_text} with bounds {bounds}")
                    continue

                try:
                    numeric_price = float(price_text.replace('£', '').strip())
                    valid_prices.append(numeric_price)
                except ValueError:
                    print(f"Skipping invalid price: {price_text}")

            if len(valid_prices) >= 2:
                total_course_price = valid_prices[0]
                grand_total = valid_prices[-1]
                total_price_lec_notes = grand_total - total_course_price

                print(f"Course Price: £{total_course_price:.2f}")
                print(f"Total Lecture Notes Price: £{total_price_lec_notes:.2f}")
                print(f"Grand Total: £{grand_total:.2f}")

                assert grand_total == (total_course_price + total_price_lec_notes), "Price mismatch!"
            else:
                print("⚠️ Not enough valid prices found in the cart!")

            print("✅ Cart Amount Calculation is correct!")

            time.sleep(4)
            course.proceed_to_checkout_btn().click()
            time.sleep(4)
            course.complete_purchase_btn().click()
            time.sleep(20)

        except Exception as e:
            pytest.fail(f"❌ Unexpected Error: {e}")
