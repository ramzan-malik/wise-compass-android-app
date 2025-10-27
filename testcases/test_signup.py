import pytest
import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PageObjects.Signup import Signup
from Utilities.counter import get_next_counter


@pytest.mark.parametrize(
    "appium_driver", [
        {
            "test_type": "native",
            "device_name": "emulator-5554",
            "platform_name": "Android",
            "app_package": "com.wise.compass",
            "app_activity": "com.wise.compass.beta.MainActivity",
            "no_reset": True
        }
    ],
    indirect=True
)
class TestUserRegistration:

    def scroll_to_year(self, appium_driver, target_year="1994"):
        max_scrolls = 10

        try:
            appium_driver.find_element(AppiumBy.ID, "android:id/date_picker_header_year").click()
            time.sleep(1)
            list_view_xpath = '//android.widget.ListView[contains(@resource-id, "date_picker_year_picker")]'
            list_view = appium_driver.find_element(AppiumBy.XPATH, list_view_xpath)
            print("✅ ListView found, starting scroll...")

            for _ in range(max_scrolls):
                try:
                    year_xpath = f'//android.widget.TextView[contains(@text, "{target_year}")]'
                    year_element = appium_driver.find_element(AppiumBy.XPATH, year_xpath)

                    if year_element.is_displayed():
                        print(f"✅ Found year: {year_element.text}, clicking...")
                        year_element.click()
                        return
                except NoSuchElementException:
                    print(f"🔄 Scrolling to find year: {target_year}...")

                appium_driver.execute_script("mobile: scrollGesture", {
                    "elementId": list_view.id,
                    "direction": "up",
                    "percent": 2.0
                })
                time.sleep(1)

            pytest.fail(f"❌ Unable to find the year '{target_year}' after {max_scrolls} scrolls.")
        except NoSuchElementException as e:
            pytest.fail(f"❌ Error: {e}")

    def test_register_user(self, appium_driver):
        try:

            signupuser = Signup(appium_driver)
            register_locator = signupuser.register_new_user()
            register_locator.click()
            time.sleep(3)

            dob_field = appium_driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Date of Birth*']")
            dob_field.click()
            time.sleep(1)
            self.scroll_to_year(appium_driver, "1994")
            appium_driver.find_element(AppiumBy.ID, "android:id/button1").click()
            print("✅ Date of birth selected successfully!")
            time.sleep(2)
            signupuser.first_name().send_keys("QA")
            signupuser.last_name().send_keys("Automation")
            signupuser.country_code().click()
            time.sleep(3)
            signupuser.enter_country_name().send_keys("United Kingdom")
            time.sleep(2)
            signupuser.select_country_name().click()
            time.sleep(3)
            signupuser.phone_number().send_keys("(0)121 496 0999")
            counter = get_next_counter()
            signupuser.email_user().send_keys(f"qa_automation+{counter}@hijazworld.com")
            wait = WebDriverWait(appium_driver, 5)
            wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, "//android.widget.EditText[@text='Password*']"))).send_keys("QA_automation@12345")
            wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, "//android.widget.EditText[@text='Confirm Password*']"))).send_keys("QA_automation@12345")
            # time.sleep(2)
            # signupuser.phone_number2().click()
            time.sleep(2)

            signupuser.checkbox_1().click()
            signupuser.checkbox_2().click()
            signupuser.signup_captcha().click()
            time.sleep(2)
            input("Please solve the CAPTCHA and press Enter to continue...")

            # wait = WebDriverWait(appium_driver, 15)
            # wait.until(EC.invisibility_of_element_located((AppiumBy.XPATH, "//android.widget.FrameLayout[@resource-id='android:id/content']")))
            # time.sleep(5)
            wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[@text='CREATE ACCOUNT']"))).click()
            time.sleep(4)

            appium_driver.terminate_app("com.wise.compass.beta")
            time.sleep(2)

        except TimeoutException:
            pytest.fail("❌ Timeout Error: Element not found within the expected time.")
        except NoSuchElementException as e:
            pytest.fail(f"❌ NoSuchElementException: {e}")
        except Exception as e:
            pytest.fail(f"❌ Unexpected Error: {e}")
