from appium.webdriver.common.appiumby import AppiumBy


class VideoAndQuiz:
    def __init__(self, driver):
        self.driver = driver

    enrolledcoursesallbtn = (AppiumBy.XPATH, "(//android.view.ViewGroup[@content-desc='ALL']/android.view.ViewGroup)[1]")
    selectingcourse = (AppiumBy.XPATH, "//android.widget.TextView[@text='course with audio']")
    playvideobtn = (AppiumBy.XPATH, "(//android.view.ViewGroup[@index='0']/android.view.ViewGroup[@index='2'])[2]")
    playaudiobtn = (AppiumBy.XPATH, "(//android.view.ViewGroup[@index='0']/android.view.ViewGroup[@index='3'])[last()]")
    startaudiobtn = (AppiumBy.XPATH, "(//android.view.ViewGroup[@index='8'])")
    testbtn = (AppiumBy.XPATH, "//android.view.ViewGroup[@index='0']/android.view.ViewGroup[@index='4']")
    proceedtoquizbtn = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='PROCEED TO QUIZ']")
    startquizbtn = (AppiumBy.XPATH, "(//android.view.ViewGroup[@index='0']/android.widget.TextView[@index='0'])[last()-1]")
    selectoption = (AppiumBy.XPATH, "(//android.widget.FrameLayout[@resource-id='android:id/content']/android.widget.FrameLayout//android.view.ViewGroup[.//android.widget.TextView[@text='pasta']])[last()]")
    submitanswer = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='SUBMIT ANSWER']/android.view.ViewGroup")




    def selecting_course(self):
        return self.driver.find_element(*VideoAndQuiz.selectingcourse)

    def enrolled_course_all_btn(self):
        return self.driver.find_element(*VideoAndQuiz.enrolledcoursesallbtn)

    def play_video_btn(self):
        return self.driver.find_element(*VideoAndQuiz.playvideobtn)

    def play_audio_btn(self):
        return self.driver.find_element(*VideoAndQuiz.playaudiobtn)

    def start_audio_btn(self):
        return self.driver.find_element(*VideoAndQuiz.startaudiobtn)

    def test_btn(self):
        return self.driver.find_element(*VideoAndQuiz.testbtn)

    def proceed_to_quiz_btn(self):
        return self.driver.find_element(*VideoAndQuiz.proceedtoquizbtn)

    def start_quiz_btn(self):
        return self.driver.find_element(*VideoAndQuiz.startquizbtn)

    def select_option(self):
        return self.driver.find_element(*VideoAndQuiz.startquizbtn)


    def submit_anwer(self):
        return self.driver.find_element(*VideoAndQuiz.submitanswer)


