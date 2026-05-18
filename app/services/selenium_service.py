from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


class SeleniumApplyBot:
    def __init__(self):
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install())
        )

    def login_linkedin(self, email: str, password: str):
        self.driver.get("https://www.linkedin.com/login")
        time.sleep(2)
        self.driver.find_element(By.ID, "username").send_keys(email)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.XPATH, '//button[@type="submit"]').click()

    def apply_job(self, job_url: str):
        self.driver.get(job_url)
        time.sleep(5)
        buttons = self.driver.find_elements(By.TAG_NAME, "button")
        for button in buttons:
            if "Easy Apply" in button.text:
                button.click()
                break