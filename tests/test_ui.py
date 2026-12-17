from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_text_box(browser):
    full_name = "Alexander Lapshin"
    wait = WebDriverWait(browser, 10)

    browser.get("https://demoqa.com/text-box")

    name_field = wait.until(
        EC.visibility_of_element_located((By.ID, "userName"))
    )
    name_field.send_keys(full_name)

    submit_button = browser.find_element(By.ID, "submit")
    submit_button.send_keys(Keys.ENTER)

    result = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#output #name"))
    )
    assert result.text == f"Name:{full_name}"