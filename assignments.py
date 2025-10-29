#Programs:

# print numbers from 1 to 100 without using for
# Find the largest number in a list using loop
# Find the factorial of a number using loop
# count the numbers of vowels in string
# Count how many times each characters occurs in a string



# 1. print numbers from 1 to 100 without using for
# x=1
# while x <= 100:
#     print (x)
#     x=x+1


# 2.Find the largest number in a list using loop
# numbers = [10, 20, 30, 40]
# for n in numbers:
#     print(max(numbers))



#3. Find the factorial of a number using loop
# x=5
# f=1
# for i in range(1, x+1):
#     f*=i
# print(f)

# count the numbers of vowels in string

# text = input("Enter your text:")
# vowels = "aeiouAEIOU"
# a = 0
#
# for char in text:
#     if char in vowels:
#         a += 1
#
#print("Total vowels:", a)


# Count how many times each characters occurs in a string
# text = input("Enter a string: ")
# counts = {}
#
# for char in text:
#     counts[char] = counts.get(char, 0) + 1
#
# print("Character counts:", counts)




#----------Amazon drop down options
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.select import Select
# driver = webdriver.Chrome()
# import time
# driver.get("https://www.amazon.com/primebigdealdays?ref_=nav_cs_td_pbdd_dt_cr/")
#
# driver.maximize_window()
# time.sleep(2)
# print ("Amazon website tested")
# a = driver.find_element(By.XPATH, "//select[@id= 'searchDropdownBox']")
# drop_down = Select(a)
# drop_down.select_by_visible_text("Beauty & Personal Care")
# time.sleep(3)
# print("Beauty & Personal Care dropdown tested")

# drop_down.select_by_value("search-alias=mobile-apps")
# time.sleep(3)
# print("Mobile apps dropdown tested")

# drop_down.select_by_index(7)
# time.sleep(3)
# print("Amazon Pharmacy Dropdown tested")
# driver.quit()



#-----Amazon total no of Mobile phones

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# driver=webdriver.Chrome()
# driver.get("https://www.amazon.in/b?node=65988630031&ref_=Br_MuCl_QAHzEditorial_en_IN_test_multiAk_1_2_1&pf_rd_r=HC3RCG6Y1PPRFA44AVJE&pf_rd_p=15cafa9c-f61f-471e-a365-d48c10311cda&pf_rd_m=A1VBAL9TL5WCBF&pf_rd_s=merchandised-search-11&pf_rd_t=&pf_rd_i=1389401031")
# driver.maximize_window()
#
# links = driver.find_elements(By.XPATH,"//a")
# print("Total no of Mobile phones:",len(links))
#=======

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# driver=webdriver.Chrome()
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
#
# links = driver.find_elements(By.XPATH,"//a[text()='All Mobile Phones']")
# print("Total no of links:",len(links))
#
# for link in links:
#    print(link.text)
# driver.quit()
#------------Add to cart

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import time
# driver=webdriver.Chrome()
# driver.get("https://www.saucedemo.com/inventory.html")
# driver.maximize_window()
# time.sleep(3)
# wait = WebDriverWait(driver, 10)
#
# button = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@class='btn_primary btn_inventory'][1]")))
# button.click()
# print("Add to cart is done")
# driver.quit()


#===========Adding the two product and complet the checkout flow

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import time
# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://www.saucedemo.com")
# #driver.implicitly_wait(10)
# driver.find_element(By.ID, "user-name").send_keys("standard_user")
#
# time.sleep(4)
# driver.find_element(By.ID, "password").send_keys("secret_sauce")
# time.sleep(2)
# driver.find_element(By.ID, "login-button").click()
# time.sleep(2)
# print("Logged in successfully")
#
#
# wait = WebDriverWait(driver, 10)
#
# product1 = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@data-test='add-to-cart-sauce-labs-backpack']")))
# product1.click()
# print("Add to cart Product 1 is done")
# time.sleep(2)
# wait = WebDriverWait(driver, 10)
#
# product2 = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@data-test='add-to-cart-sauce-labs-bike-light']")))
# product2.click()
# time.sleep(3)
# print("Add to cart Product 2 is done")
#
# # Click to the cart icon
# wait = WebDriverWait(driver, 10)
# time.sleep(2)
# cart = wait.until(EC.element_to_be_clickable((By.XPATH,"//a[@class='shopping_cart_link']")))
# cart.click()
#
# time.sleep(3)
# wait = WebDriverWait(driver, 10)
#
# checkout = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@class='btn btn_action btn_medium checkout_button ']")))
# checkout.click()
#
# print("Checkout done")
# time.sleep(5)
#
# driver.implicitly_wait(10)
# driver.find_element(By.ID, "first-name").send_keys("Manjusha")
#
# time.sleep(2)
# driver.find_element(By.ID, "last-name").send_keys("Mendhe")
# time.sleep(2)
# driver.find_element(By.ID, "postal-code").send_keys("32826")
#
# driver.find_element(By.ID, "continue").click()
# time.sleep(2)
# print("Checkout information is Done")
# time.sleep(2)
# driver.find_element(By.ID, "finish").click()
# time.sleep(3)
# print("Order is complete")
# driver.quit()

#===========Amazon scroll bottom and click

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# import time
# driver = webdriver.Chrome()
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# time.sleep(5)


#Scroll to the element using scrollIntoView()
# driver.execute_script("arguments[0].scrollIntoView({ behavior: 'smooth' });", element_to_scroll_to)
#time.sleep(3)
#
# # Scroll down by 1000 pixels
# scroll_down_script = "window.scrollBy(0, 1000);"
# driver.execute_script(scroll_down_script)
# time.sleep(3)
#
# # Scroll down by 3000 pixels
# scroll_down_script_a = "window.scrollBy(0, 2000);"
# driver.execute_script(scroll_down_script_a)
# time.sleep(3)
#
# # Scroll up by 1000 pixels
# scroll_up_script = "window.scrollBy(0, 5000);"
# driver.execute_script(scroll_up_script)
# time.sleep(3)
#
# # Scroll back to the top of the page
# scroll_to_bottom_script = "window.scrollTo(0, document.body.scrollHeight);"
# driver.execute_script(scroll_to_bottom_script)
# time.sleep(3)
# wait = WebDriverWait(driver, 10)
# clickamazon= wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='nav-logo-base nav-sprite']")))
# clickamazon.click()
# print("Amazon click is done")
# driver.quit()



