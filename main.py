from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

driver.get("https://erooohaaa.github.io/Eurovia/#/")

Select(wait.until(EC.element_to_be_clickable(
    (By.ID, "from-city")
))).select_by_value("LHR")
sleep(2)

Select(driver.find_element(By.ID, "to-city")).select_by_value("CDG")
sleep(2)

driver.find_element(By.CSS_SELECTOR, "#search-button").click()

flights = wait.until(EC.visibility_of_all_elements_located(
    (By.XPATH, '//article[contains(@class, "flight-card")]')
))
assert all("LHR" in f.text and "CDG" in f.text for f in flights)

print(f"Тест пройден. Найдено рейсов: {len(flights)}")
input("Нажми Enter для закрытия")
driver.quit()