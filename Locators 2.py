from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://www.facebook.com/")
driver.maximize_window()

# tag & id combination in CSS Selector
# syntax => tagname#valueofID
driver.find_element(By.CSS_SELECTOR,"input#_R_1h6kqtmappb6amH1_").send_keys("abc")  # or written as
#driver.find_element(By.CSS_SELECTOR,"#_R_1h6kqtmappb6amH1_").send_keys("abc")  # this directly id can not used # is required
#input("Enter any key to exit")


#tag & class
# syntaz=> tagname.valueofClass
driver.find_element(By.CSS_SELECTOR,"input.x9f619").send_keys("abc@gmail.com") # classname same rhege dono field ke liye


# tag attributes
#syntax=> tagname[attribute=value]
driver.find_element(By.CSS_SELECTOR,"input[aria-invalid=false]").send_keys("abc@gmail.com")


#tag, class & attribute
#syntax=> tagname.valueofClass[attribute=value]
driver.find_element(By.CSS_SELECTOR,"input.x9f619[type=password]").send_keys("abc")
input("Press enter to exit...")