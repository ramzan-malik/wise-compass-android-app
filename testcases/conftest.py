import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

from TestData.LoginData import LoginData


@pytest.fixture(scope="class")
def appium_driver(request):
    params = getattr(request, "param", {})
    test_type = params.get("test_type", "native")
    device_name = params.get("device_name", "emulator-5554")
    platform_name = params.get("platform_name", "Android")
    no_reset = params.get("no_reset", True)

    options = UiAutomator2Options()
    options.platform_name = platform_name
    options.device_name = device_name
    options.no_reset = no_reset

    if test_type == "native":
        app_package = params.get("app_package")
        app_activity = params.get("app_activity")
        options.app_package = app_package
        options.app_activity = app_activity
        print("✅ Starting Appium for Native App...")

    elif test_type == "browser":
        browser_name = params.get("browser_name", "Chrome")
        chromedriver_path = params.get("chromedriver_executable", "/Users/mac/Desktop/Setups/chromedriver-mac-x64/chromedriver")

        options.browser_name = browser_name
        options.chromedriver_executable = chromedriver_path
        print("🌐 Starting Appium for Mobile Chrome...")

    driver = webdriver.Remote("http://localhost:4723", options=options)
    time.sleep(5)
    yield driver
    driver.quit()


@pytest.fixture(params=LoginData.Login_data_sets)
def get_mylogindata(request):
    return request.param