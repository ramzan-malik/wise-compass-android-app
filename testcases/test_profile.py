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
from PageObjects.Cards import Cards
from PageObjects.Course import Course
from PageObjects.Login import Login
from PageObjects.Profile import Profile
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
class TestProfile(BaseClass):

    def test_profile(self, get_mylogindata, appium_driver):
        try:

            self.driver = appium_driver
            profile = Profile(self.driver)
            course = Course(self.driver)
            cards = Cards(self.driver)

            self.login_to_page(get_mylogindata)
            time.sleep(2)
            wait = WebDriverWait(appium_driver, 10)
            wait.until(EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Good')]")))

            print("Going to Edit Profile")
            time.sleep(5)
            cards.profile_settings_btn().click()
            time.sleep(2)
            profile.edit_profile_btn().click()
            time.sleep(2)
            appium_driver.execute_script("mobile: swipeGesture", {
                "left": 500,
                "top": 800,
                "width": 500,
                "height": 700,
                "direction": "up",
                "percent": 0.4
            })
            time.sleep(3)
            profile.select_gender().click()
            time.sleep(1)
            profile.male_option().click()
            time.sleep(2)
            profile.select_occupation().click()
            time.sleep(2)
            profile.engineering_option().click()
            time.sleep(2)
            profile.add_address().send_keys("testing address 12345")
            profile.add_city().send_keys("Lahoree 1234")
            profile.add_country().send_keys("Pakistan")
            profile.add_postal_code().send_keys("54000")
            time.sleep(2)
            profile.save_btn().click()
            time.sleep(5)
            appium_driver.back()
            time.sleep(5)

        except Exception as e:
                pytest.fail(f"❌ Unexpected Error: {e}")
