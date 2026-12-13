#learning locators and its types
#id, name, linktest, partial link test used to identify single web element

from selenium import webdriver

from selenium.webdriver.common.by import By

from selenium.webdriver.chrome.service import Service

service = Service()
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
driver.maximize_window()   # maximize the window size

# ID locator
driver.find_element(By.ID,"user-name").send_keys("standard_user")
input("Press enter to close the browser...")



# Link test and partial link test

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/")
driver.maximize_window()

driver.find_element(By.LINK_TEXT, "A/B Testing").click()
driver.find_element(By.PARTIAL_LINK_TEXT, "A/B").click()
driver.find_element(By.LINK_TEXT, "Form Authentication").click() #Login page hyperlink

driver.get("https://flipkart.com/")
driver.find_element(By.CSS_SELECTOR,"input[type='text']").send_keys("Laptop")
input("Press Enter to close browser")
driver.quit()

# classname, tagname used for finding more than one element

driver = webdriver.Chrome()
driver.get("https://flipkart.com/")
driver.maximize_window()
prices=driver.find_elements(By.CLASS_NAME,"pU9R5m")
print(len(prices))
input("Enter any key to exit")
driver.quit()

prices = driver.find_elements(By.CLASS_NAME, "v1zwn21n")

print("Total elements found:", len(prices))
for price in prices:
    print(price.text)

links= driver.find_elements(By.TAG_NAME, "a")
print(len(links))   # 446 total number of links on home page

sliders = driver.find_elements(By.CLASS_NAME, "_3n8fna1co")
print(len(sliders)) # 197 total no of sliders on home page
# tag name & class name mostly used for finding multiple elements
