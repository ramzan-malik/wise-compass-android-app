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
from PageObjects.Support import Support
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
class TestSupport(BaseClass):

    def test_support(self, get_mylogindata, appium_driver):
        try:

            self.driver = appium_driver
            support = Support(self.driver)
            course = Course(self.driver)

            self.login_to_page(get_mylogindata)
            time.sleep(2)
            wait = WebDriverWait(appium_driver, 10)
            wait.until(EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Good')]")))

            print("Going to Create a Support Ticket")
            time.sleep(5)

            support.support_btn().click()
            time.sleep(2)
            support.contact_support_btn().click()
            time.sleep(1)
            support.report_issue_btn().click()
            time.sleep(1)
            support.support_ticket_type().click()
            time.sleep(1)
            support.select_other_option().click()
            time.sleep(1)
            support.support_enter_description().send_keys("Testing Description")
            time.sleep(1)
            support.support_upload_image_btn().click()
            appium_driver.implicitly_wait(5)
            first_image = appium_driver.find_element(AppiumBy.XPATH,   "//androidx.compose.ui.platform.ComposeView/android.view.View/android.view.View/android.view.View[5]/android.view.View[2]/android.view.View[2]/android.view.View")
            first_image.click()
            time.sleep(5)
            appium_driver.find_element(AppiumBy.XPATH, "//androidx.compose.ui.platform.ComposeView/android.view.View/android.view.View/android.view.View[6]/android.view.View[3]/android.widget.Button").click()
            time.sleep(2)
            support.support_create_ticket_btn().click()
            time.sleep(5)

        except Exception as e:
                pytest.fail(f"❌ Unexpected Error: {e}")
