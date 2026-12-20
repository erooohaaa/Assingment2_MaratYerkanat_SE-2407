from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

driver.get("https://erooohaaa.github.io/Eurovia/#/login")
wait.until(EC.visibility_of_element_located((By.ID, "email"))).send_keys("marat@eurovia.test")
sleep(1)
driver.find_element(By.ID, "password").send_keys("Eurovia123!")
sleep(2)
driver.find_element(By.ID, "login-button").click()

assert wait.until(EC.visibility_of_element_located((By.ID, "user-greeting"))).text == "Привет, Марат"
sleep(3)

driver.find_element(By.XPATH, '//button[@id="logout-button"]').click()
wait.until(EC.visibility_of_element_located((By.ID, "login-button")))
assert not driver.find_elements(By.ID, "user-greeting")

print("Тест пройден")
input("Нажми Enter для закрытия")
driver.quit()