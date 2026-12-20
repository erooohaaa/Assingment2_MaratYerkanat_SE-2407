from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

def element(selector):
    item = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", item)
    sleep(2)
    return item

driver.get("https://erooohaaa.github.io/Eurovia/#/login")
element("#email").send_keys("marat@eurovia.test")
element("#password").send_keys("Eurovia123!")
element("#login-button").click()
element("#user-greeting")
sleep(2)

element("#nav-flights").click()
element("#search-button").click()
sleep(3)
element(".select-flight").click()

element("#first-name-0").send_keys("Марат")
element("#last-name-0").send_keys("Ерканат")
element("#contact-phone").send_keys("+77000000000")
element("#accept-terms").click()
sleep(2)
element("#continue-to-seats").click()
sleep(2)
element("#auto-seats").click()
sleep(2)
element("#confirm-booking").click()

wait.until(EC.title_is("Eurovia | Бронирование подтверждено"))
assert driver.title == "Eurovia | Бронирование подтверждено"
assert element("#booking-reference").text.startswith("EV")

print("Тест пройден")
input("Нажми Enter для закрытия")
driver.quit()