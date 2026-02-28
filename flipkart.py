import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
options=Options()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=options)
wait=WebDriverWait(driver,10)
driver.get("https://www.flipkart.com")
time.sleep(2)
try:
    close_btn=wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'X')]")))
    close_btn.click()
except:
    time.sleep(1)
    search_box=wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"input[name='q']")))
    search_box.click()
    search_box.clear()
    search_box.send_keys("Bluetooth Speakers")
    search_box.send_keys(Keys.ENTER)
    time.sleep(2)
    wait=WebDriverWait(driver,10)
try:
    driver.execute_script("window.scrollBy(0,300);")
    boat_brand=wait.until(EC.element_to_be_clickable((By.XPATH,"//div[contains(text(),'boAt')]")))
    driver.execute_script("arguments[0].scroll IntoView();",boat_brand)
    boat_brand.click()
except:
    search_box=wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"input[name='q']")))
    search_box.click()
    search_box.clear()
    search_box.send_keys("boAt brand Bluetooth Speakers")
    search_box.send_keys(Keys.ENTER)
    print("boAt filter done")
    time.sleep(2)
try:
    rating_option=wait.until(
    EC.element_to_be_clickable((By.XPATH,"//div[contains(text(),'Price--Low to High')]")))
    rating_option.click()
    search_box.send_keys("Price--Low to High")
except:
    print("rating option done")
    time.sleep(2)
try:
    rating_option=wait.until(
    EC.element_to_be_clickable((By.XPATH,"//div[contains(text(),' 4*&above')]")))
    rating_option.click()
except:
    print("rating option not found")
    time.sleep(2)
    first_product=wait.until(
        EC.element_to_be_clickable((By.XPATH,"(//a[contains(@href,'/p/')])[1]"))
    )
product_url=first_product.get_attribute('href')
driver.execute_script("window.open(arguments[0]);",product_url)
driver.switch_to.window(driver.window_handles[1])
try:
    add_to_cart=WebDriverWait(driver,15).until(
        EC.presence_of_all_elements_located((By.xpath,"//button[contains(text(),'Add to cart')]")))
except:
    pass
time.sleep(2)
try:
    offers_section=driver.find_elements(By.XPATH,"//div[contains(text(),'Available offers')]")
    if offers_section:
        offers=driver.find_elements(By.XPATH,"//div[contains(text(),Ávailable offers')]/following-sibling::div//li")
        print(f"Number of offers:{len(offers)}")
    else:
        print("No available offers section found")
except:
    print("error checking offers")
try:
    add_btn=driver.find_element(By.XPATH,"//button[contains(text(),'Add to cart')]")
    if add_btn.is_enabled():
        add_btn.click()

        driver.save_screenshot("cart_result.png")
        print("Added to cart")

    else:
           driver.save_screenshot("result.png")
           print("product unavailable")
except:
           driver.save_screenshot("result.png")
           print("Add to cart button not found")
           time.sleep(3)
driver.quit()
        
    
