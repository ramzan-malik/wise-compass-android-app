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
class TestCards(BaseClass):

    def test_card(self, get_mylogindata, appium_driver):
        try:

            self.driver = appium_driver
            cards = Cards(self.driver)
            course = Course(self.driver)

            self.login_to_page(get_mylogindata)
            time.sleep(2)
            wait = WebDriverWait(appium_driver, 10)
            wait.until(EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Good')]")))

            print("Going to add Card Details")
            time.sleep(5)
            cards.profile_settings_btn().click()
            time.sleep(2)
            cards.select_cards_btn().click()

            time.sleep(2)
            try:
                wait = WebDriverWait(appium_driver, 10)
                wait.until(EC.element_to_be_clickable(cards.delete_btn())).click()
                wait.until(EC.element_to_be_clickable(cards.delete_confirm_btn())).click()
            except:
                print("Card is not yet present, Pls add one")
                time.sleep(3)

            cards.add_a_card().click()
            time.sleep(2)
            cards.card_holder_name().send_keys("Testing Card")
            time.sleep(3)
            cards.card_number_details().send_keys("4242 4242 4242 4242")
            time.sleep(1)
            cards.add_card_expiry().send_keys("0440")
            time.sleep(1)
            cards.add_card_cvc().send_keys("424")
            cards.card_save().click()
            time.sleep(3)
            appium_driver.back()
            time.sleep(4)

        except Exception as e:
                pytest.fail(f"❌ Unexpected Error: {e}")
