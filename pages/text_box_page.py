import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class TextBoxPage:
    def __init__(self, browser):
        self.browser = browser
        self.wait = WebDriverWait(browser, 10)

    @allure.step("Открыть форму Text Box")
    def open(self):
        self.browser.get("https://demoqa.com/text-box")

    @allure.step("Ввести имя: {full_name}")
    def fill_full_name(self, full_name):
        name_field = self.wait.until(
            EC.visibility_of_element_located((By.ID, "userName"))
        )
        name_field.send_keys(full_name)

    @allure.step("Отправить форму клавишей Enter")
    def submit(self):
        self.browser.find_element(By.ID, "submit").send_keys(Keys.ENTER)

    @allure.step("Прочитать имя в блоке результата")
    def get_submitted_name(self):
        result = self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#output #name"))
        )
        return result.text