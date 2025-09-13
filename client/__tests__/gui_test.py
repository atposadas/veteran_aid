from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest

class TestAppNavigation(unittest.TestCase):
    @classmethod
    def setUpClass(self):
        # Configure Selenium WebDriver (use your preferred browser driver)
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--headless")
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.implicitly_wait(10)  # Implicit wait for element presence
        self.driver.get("https://vetsaid.me/")
        self.wait = WebDriverWait(self.driver, 10)

    def tearDown(self):
        self.driver.close()

    def navigate_to_page(self, link_text):
        link = self.driver.find_element(By.LINK_TEXT, link_text)
        link.click()

    def test_home_page_navigation(self):
        # Test navigation from Home to About
        self.navigate_to_page("About")
        self.assertEqual(self.driver.current_url, "https://vetsaid.me/about", "Navigating to About did not redirect to the expected URL.")

        # Test navigation from About back to Home
        self.navigate_to_page("Home")
        self.assertEqual(self.driver.current_url, "https://vetsaid.me/", "Navigating to Home did not redirect to the expected URL.")

    def test_housing_page_navigation(self):
        # Test navigation from Home to Housing
        self.navigate_to_page("Housing")
        self.assertEqual(self.driver.current_url, "https://vetsaid.me/housing", "Navigating to Housing did not redirect to the expected URL.")

        # Test navigation from Housing to a Housing instance (replace with your instance URL)
        self.navigate_to_page("Housing Instance Link")
        self.assertTrue(self.driver.current_url.startswith("https://vetsaid.me/housing/"), "Navigating to Housing instance did not redirect to the expected URL.")

        # Test navigation from Housing instance back to Housing
        self.driver.back()
        self.wait.until(EC.url_contains("/housing"))
        self.assertEqual(self.driver.current_url, "https://vetsaid.me/housing", "Going back from Housing instance did not redirect to Housing.")

    def test_health_page_navigation(self):
        # Test navigation from Home to Health page
        self.navigate_to_page("Healthcare Facilities")
        self.assertEqual(self.driver.current_url, "https://vetsaid.me/health", "Navigating to Health page did not redirect to the expected URL.")

        # Test navigation from Health page to a Health instance (replace with your instance URL)
        self.navigate_to_page("Health Instance Link")
        self.assertTrue(self.driver.current_url.startswith("https://vetsaid.me/health/"), "Navigating to Health instance did not redirect to the expected URL.")

        # Test navigation from Health instance back to Health page
        self.driver.back()
        self.wait.until(EC.url_contains("/health"))
        self.assertEqual(self.driver.current_url, "https://vetsaid.me/health", "Going back from Health instance did not redirect to Health page.")

    def test_jobs_page_navigation(self):
        # Test navigation from Home to Jobs page
        self.navigate_to_page("Career Center")
        self.assertEqual(self.driver.current_url, "https://vetsaid.me/jobs", "Navigating to Jobs page did not redirect to the expected URL.")

        # Test navigation from Jobs page to a Jobs instance (replace with your instance URL)
        self.navigate_to_page("Jobs Instance Link")
        self.assertTrue(self.driver.current_url.startswith("https://vetsaid.me/jobs/"), "Navigating to Jobs instance did not redirect to the expected URL.")

        # Test navigation from Jobs instance back to Jobs page
        self.driver.back()
        self.wait.until(EC.url_contains("/jobs"))
        self.assertEqual(self.driver.current_url, "https://vetsaid.me/jobs", "Going back from Jobs instance did not redirect to Jobs page.")
        
    @classmethod
    def tearDownClass(self):
        self.driver.quit()

    if __name__ == "__main__":
        unittest.main()