import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re

@pytest.mark.parametrize(
    "appium_driver", [
        {
            "test_type": "browser",  # <-- Ensure it's set to 'browser' for Chrome testing
            "platform_name": "Android",
            "device_name": "emulator-5554",
            "browser_name": "Chrome",
            "no_reset": True,
            "chromedriver_executable": "/Users/mac/Desktop/Setups/chromedriver-mac-x64/chromedriver"
        }
    ],
    indirect=True
)
class TestEmailVerification:
    verification_link = ""
    final_username = ""

    def test_verify_email(self, appium_driver):
        """Test case to open Chrome, log in to Outlook, and extract the verification link."""
        driver = appium_driver
        driver.get("https://outlook.office.com/mail/qa_automation@hijazworld.com/")
        time.sleep(3)

        wait = WebDriverWait(driver, 15)
        email_field = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='email']")))
        email_field.send_keys("ramzan.malik@itroadway.com")
        driver.find_element(By.XPATH, "//input[@type='submit']").click()
        time.sleep(3)

        password_field = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@name='passwd']")))
        password_field.send_keys("QAautomation@12345")
        driver.find_element(By.XPATH, "//input[@type='submit']").click()
        time.sleep(5)

        wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='display-sign-container']")))
        time.sleep(2)
        wait.until(EC.invisibility_of_element_located((By.XPATH, "//div[@class='display-sign-container']")))
        time.sleep(5)

        wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='checkbox']"))).click()
        time.sleep(2)
        wait.until(EC.presence_of_element_located((By.XPATH, "//input[@id='idBtn_Back']"))).click()
        time.sleep(3)

        search_field = wait.until(
            EC.presence_of_element_located((By.XPATH, "//button[contains(@aria-label, 'Search')]")))
        time.sleep(2)
        search_field.click()
        time.sleep(2)

        searchbox = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='search']")))
        time.sleep(2)
        searchbox.send_keys("Verification Email")
        time.sleep(2)
        searchbox.send_keys(Keys.ENTER)
        time.sleep(8)

        selectemail = wait.until(EC.presence_of_element_located(
            (By.XPATH, "(//div[contains(@role,'button') and contains (@aria-label,'Verification Email')])[2]")
        ))
        time.sleep(3)
        selectemail.click()
        time.sleep(7)

        element = driver.find_element(By.XPATH, "(//tbody)[5]")
        time.sleep(3)
        text_content = element.text
        print(text_content)

        verification_data = re.findall(
            r'https://platform\.hijazworld(?:dev|test)?\.com/\?verification_token=([^\s&]+)&username=([^\s&]+)',
            text_content
        )

        username_matches = re.findall(r'Please note your login-id \(username\)\s+([^\s]+)', text_content)

        if verification_data:
            token, username = verification_data[0]
            self.final_username = username
            self.verification_link = f'https://platform.hijazworld{"dev" if "dev" in text_content else "test"}.com/?verification_token={token}&username={username}'

            print("✅ Verification Link:", self.verification_link)
            print("✅ System-generated Username:", self.final_username)
            time.sleep(2)
            driver.execute_script("window.open('');")
            time.sleep(2)
            window_handles = driver.window_handles
            driver.switch_to.window(window_handles[-1])
            driver.get(self.verification_link)
            time.sleep(3)
        elif username_matches:
            self.final_username = username_matches[0]
            print("✅ System-generated Username:", self.final_username)
        else:
            print("❌ Verification link or username not found in the email.")
