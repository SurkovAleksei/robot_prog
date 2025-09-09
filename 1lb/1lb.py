from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import Select
#вариант А, Г, В, Б, Г
log = 'performance_glitch_user'
passw = 'secret_sauce'
site = 'https://www.saucedemo.com/'
#1
driver = webdriver.Chrome()
driver.get(site)
time.sleep(5)
#2
login = driver.find_element(by=By.ID, value="user-name")
#print(login)
login.clear()
login.send_keys(log)
pas = driver.find_element(by=By.ID, value="password")
#print(pas)
pas.clear()
pas.send_keys(passw)
button = driver.find_element(by=By.ID, value="login-button")
button.click()
time.sleep(5)
#3
select_element  = driver.find_element(by=By.CLASS_NAME, value="product_sort_container")
select = Select(select_element)
option_list = select.options
select.select_by_value('lohi')
time.sleep(5)
#4
tov = driver.find_element(By.CLASS_NAME, "inventory_list")
tov1 = tov.find_elements(By.CLASS_NAME, "inventory_item")
tov_last=tov1[-1]
btn_tov_last = tov_last.find_element(By.ID, "add-to-cart-sauce-labs-fleece-jacket")
btn_tov_last.click()
time.sleep(5)
#5
kors = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
kors.click()
time.sleep(5)
checkout = driver.find_element(By.CSS_SELECTOR, ".btn_action.btn_medium.checkout_button")

checkout.click()

    
time.sleep(10)