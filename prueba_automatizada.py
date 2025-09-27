from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get ("https://the-internet.herokuapp.com/login")
time.sleep(2)
user_input=driver.find_element(By.ID,"username")
passw_input=driver.find_element(By.ID,"password")
user_input.send_keys("prueba")
passw_input.send_keys("SuperSecretPassword!")
login_button=driver.find_element(By.CSS_SELECTOR, "button.radius")
login_button.click()
time.sleep(2)
try:
    success_message = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".flash.success"))
    ).text
    print("Login exitoso", success_message)
    driver.save_screenshot("01_login_exitoso.png")
except:
    error_message = driver.find_element(By.CSS_SELECTOR, "flash").text
    print("login fallido:", error_message)
    driver.save_screenshot("01_login_fallido.png")

driver.quit()