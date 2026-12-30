from selenium.webdriver.common.by import By
import time
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
# Driver Setup
URL= "https://www.automationexercise.com/"
driver = webdriver.Chrome()
driver.implicitly_wait(15)
driver.maximize_window()
driver.get(URL)
# Locator
Login_link = (By.XPATH, "//a[@href= '/login']")
login_form = (By.CLASS_NAME, "login-form")
email_field = (By.NAME, "email")
password_field = (By.NAME, "password")
login_button = (By.CSS_SELECTOR, ".login-form .btn-default")
logout_link = (By.XPATH, "//a[@href='/logout']")
error_message = (
    By.XPATH,
    "//p[contains(text(), 'Your email or password is incorrect!')]"
)
# Test Data
login_data = [
    ("stephie3@yopmail.com", "2026"),
    ("stephie3@yopmail.com", "Abc1"),
    ("john3@yopmail.com", "2026"),
]
# Login Function
def Login(driver, email, password):
     wait.until(
        EC.visibility_of_element_located(login_form)
    )

    email_input = driver.find_element(*email_field)
    password_input = driver.find_element(*password_field)

    email_input.clear()
    email_input.send_keys(email)

    password_input.clear()
    password_input.send_keys(password)

    driver.find_element(*login_button).click()
    try:
        logout = wait.until(
            EC.visibility_of_element_located(logout_link)
        )
        # Logout appears only for logged in users
        assert logout.is_displayed(), "Login Successful"
        print(f"Login successful for {email}")
        logout.click()
    except:
        error = wait.until(
            EC.visibility_of_element_located(error_message)
        )
        assert error.is_displayed()
        print(f"Login failure validated for {email}")
for email, password in login_data:
    Login(driver, email, password)
