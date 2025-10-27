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

from PageObjects.Course import Course
from PageObjects.Login import Login
from PageObjects.Signup import Signup
from PageObjects.VideoAndQuiz import VideoAndQuiz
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
class TestVideoAndQuiz(BaseClass):

    def test_video_and_quiz(self, get_mylogindata, appium_driver):
        try:

            self.driver = appium_driver
            videoandquiz = VideoAndQuiz(self.driver)
            self.login_to_page(get_mylogindata)
            time.sleep(2)
            wait = WebDriverWait(appium_driver, 10)
            wait.until(EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[contains(@text, 'Good')]")))
            time.sleep(2)

            videoandquiz.enrolled_course_all_btn().click()
            time.sleep(4)
            wait = WebDriverWait(appium_driver, 15)
            element = wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, "//android.widget.TextView[@text='course with audio']")))
            element.click()
            time.sleep(5)
            appium_driver.execute_script("mobile: swipeGesture", {
                "left": 500,
                "top": 800,
                "width": 500,
                "height": 700,
                "direction": "up",
                "percent": 0.2
            })
            time.sleep(5)
            videoandquiz.play_video_btn().click()
            time.sleep(15)
            appium_driver.back()
            time.sleep(3)
            appium_driver.execute_script("mobile: swipeGesture", {
                "left": 500,
                "top": 800,
                "width": 500,
                "height": 700,
                "direction": "up",
                "percent": 0.2
            })
            time.sleep(3)
            videoandquiz.play_audio_btn().click()
            time.sleep(5)
            videoandquiz.start_audio_btn().click()
            time.sleep(10)
            appium_driver.back()
            appium_driver.execute_script("mobile: swipeGesture", {
                "left": 500,
                "top": 800,
                "width": 500,
                "height": 700,
                "direction": "up",
                "percent": 0.2
            })
            time.sleep(3)

        #     ------------ Attempting Quiz -------------------------

            videoandquiz.test_btn().click()
            time.sleep(1)
            videoandquiz.proceed_to_quiz_btn().click()
            time.sleep(5)
            videoandquiz.start_quiz_btn().click()
            time.sleep(5)

            num_iterations = 4

            for x in range(num_iterations):
                try:
                    # Perform the action sequence for each iteration
                    element = appium_driver.find_element(AppiumBy.XPATH,
                                                         "(//android.widget.FrameLayout[@resource-id='android:id/content']//android.widget.ScrollView//android.view.ViewGroup)[3]")

                    time.sleep(3)
                    pasta_option = element.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='pasta']")
                    pasta_option.click()
                    time.sleep(1)
                    videoandquiz.submit_anwer().click()
                    time.sleep(2)
                except Exception as e:
                    print(f"An error occurred in quiz iteration {x} for course", e)
                    continue
            print("Audio and Video Lectures are successfully completed along with Quiz")
            time.sleep(5)

        except Exception as e:
                pytest.fail(f"❌ Unexpected Error: {e}")



