from appium import webdriver
from appium.options.android import UiAutomator2Options
import unittest

class TestAppium(unittest.TestCase):
    def setUp(self):
        appium_server_url = "http://localhost:4723"

        options = UiAutomator2Options().load_capabilities({
            "platformName": "Android",
            "automationName": "UiAutomator2",
            "deviceName": "emulator-5554",
            "appPackage": "com.android.uber",
            "appActivity": ".Uber"
        })

        self.driver = webdriver.Remote(appium_server_url, options=options)

    def test_find_battery(self):
        el = self.driver.find_element("xpath", "//android.widget.TextView[@text='Battery']")
        self.assertIsNotNone(el)

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
