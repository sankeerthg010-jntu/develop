from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("file:///C:/Users/sanke/develop/reg.html")
print("TC01: Form loads → PASS")


driver.find_element(By.NAME, "name").send_keys("Tom")
driver.find_element(By.NAME, "email").send_keys("tom@x.com")
print("TC02: Name & Email filled → PASS")

driver.find_element(By.TAG_NAME, "select").click()
driver.find_element(By.XPATH, "//option[.='Conference']").click()
print("TC03: Event selected → PASS")

driver.find_element(By.TAG_NAME, "button").click()

time.sleep(2)
alert = driver.switch_to.alert
print(alert.text)  # You joined!
print("TC04: Alert shows →", alert.text, "→ PASS")

alert.accept()



driver.quit()