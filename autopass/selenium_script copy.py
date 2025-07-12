from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
# import timeit

def run_selenium_for_applicant(applicant, driver_type='firefox'):


    # start = timeit.default_timer()

    if driver_type == 'firefox':
        service = Service(executable_path="C:\\webdrivers\\firefox\\geckodriver.exe")
        options = webdriver.FirefoxOptions()
        options.add_argument("--headless")
        #options.set_preference("browser.display.use_document_fonts", 0)
        #options.set_preference("permissions.default.image", 2)
        driver = webdriver.Firefox(service=service, options=options)
    else:
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_experimental_option("prefs", {"profile.managed_default_content_settings.images":2,
         "profile.default_content_setting_values.notifications":2,
         "profile.managed_default_content_settings.stylesheets":2,
         "profile.managed_default_content_settings.cookies":2,
         "profile.managed_default_content_settings.javascript":1,
         "profile.managed_default_content_settings.plugins":1,
         "profile.managed_default_content_settings.popups":2,
         "profile.managed_default_content_settings.geolocation":2,
         "profile.managed_default_content_settings.media_stream":2,})

        driver = webdriver.Chrome(options=options)
        

    
    try:
        driver.implicitly_wait(20)
        wait = WebDriverWait(driver, 60)

        driver.get("https://www.ethiopianpassportservices.gov.et/request-appointment")
        driver.find_element(By.CSS_SELECTOR, ".custom-control-label").click() # click on the checkbox to accept terms and conditions
        driver.find_element(By.CSS_SELECTOR, "a.card").click() # start the appointment process
        driver.find_element(By.CSS_SELECTOR, "a.small-12:nth-child(1)").click() # click on the first option for appointment type / new passport
    
        region_select = {
            "Addis Ababa": "Addis Ababa",
            "samara": "Afar",
            "Bahir Dar": "Amhara",
            "Dessie": "Amhara",
            "Hossana": "Central Ethiopia Regional State",
            "Dire Dawa": "Dire Dawa",
            "Gambella": "Gambella",
            "Adama": "Oromia",
            "Jimma": "Oromia",
            "Hawassa": "Sidama",
            "Jigjiga": "Somali",
            # "Wolaita Sodo": "South Ethiopia Regional State",
            "Mekelle": "Tigray",
        }


        # Location selections
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".noShadow > div:nth-child(1) > div:nth-child(1) select:nth-child(2)")))).select_by_visible_text(region_select[applicant.site])
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".noShadow > div:nth-child(1) > div:nth-child(2) select:nth-child(2)")))).select_by_visible_text(applicant.site)
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".noShadow > div:nth-child(1) > div:nth-child(3) select:nth-child(2)")))).select_by_index(1)
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.row:nth-child(4) > div:nth-child(1) > select:nth-child(2)")))).select_by_index(1)

        next_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'div.col-md-2:nth-child(3) > button:nth-child(1)')))
        next_btn.click()

        # check if the calendar is displayed !!!!!!!!!!

        
        # check if there are any enabled days in current month
        # if not go to next month
        # the following code wont cycle through years, it will only go to next month if there are no enabled days in current month, might need to be improved later
        for _ in range(6):
            days = [d for d in driver.find_elements(By.CLASS_NAME, 'react-calendar__month-view__days__day') if d.is_enabled()]
            if days:
                days[-2].click() # select the last enabled day in the current month
                break
            driver.find_element(By.CLASS_NAME, 'react-calendar__navigation__next-button').click()

        wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'btn_select'))).click() #select first time slot

        next_btn.click()



        # fill in the applicant details
        wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@name='firstName']")))
        driver.find_element(By.XPATH, "//input[@name='firstName']").send_keys(applicant.first_name.upper()) # fill in the first name
        driver.find_element(By.XPATH, "//input[@name='middleName']").send_keys(applicant.middle_name.upper()) # fill in the middle name
        driver.find_element(By.XPATH, "//input[@name='lastName']").send_keys(applicant.last_name.upper()) # fill in the last name
        driver.find_element(By.XPATH, "//input[@name='geezFirstName']").send_keys(applicant.geez_first_name) # fill in the first name in geez
        driver.find_element(By.XPATH, "//input[@name='geezMiddleName']").send_keys(applicant.geez_middle_name) # fill in the middle name in geez
        driver.find_element(By.XPATH, "//input[@name='geezLastName']").send_keys(applicant.geez_last_name) # fill in the last name in geez
        driver.find_element(By.ID, "date-picker-dialog").send_keys(applicant.birth_date.strftime('%m/%d/%Y'))  # fill in the date of birth
        driver.find_element(By.XPATH, "//input[@name='phoneNumber']").send_keys(applicant.phone_number)   # fill in the phone number
        driver.find_element(By.XPATH, "//input[@name='birthPlace']").send_keys(applicant.birth_place) # fill in the place of birth
        driver.find_element(By.XPATH, "//input[@name='birthCertificatNo']").send_keys(applicant.birth_certificate_number) # fill in the birth certificate number
        Select(driver.find_element(By.XPATH, "//select[@name='gender']")).select_by_visible_text(applicant.gender) # select gender
        Select(driver.find_element(By.XPATH, "//select[@name='martialStatus']")).select_by_visible_text(applicant.marital_status) # select marital status
        if applicant.under_18:
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'div.row:nth-child(7) > div:nth-child(3) > div:nth-child(2) > label:nth-child(2)'))).click() # under 18 checkbox
        

        next_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.MuiButton-contained')))
        next_btn.click()

        # fill in the address details
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".browser-default")))).select_by_visible_text(applicant.address_region) # select address region
        driver.find_element(By.CSS_SELECTOR, "div.required-field:nth-child(2) > div:nth-child(1) > input:nth-child(1)").send_keys(applicant.address_city.upper()) # Adress city
        next_btn.click()
        next_btn.click()

        # fill in the passport details
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".browser-default")))).select_by_visible_text(f"{applicant.passport_size} Pages") # select passport size

        next_btn.click()

        # upload the required documents
        wait.until(EC.presence_of_element_located((By.XPATH, "//input[@name='input-0']")))
        driver.find_element(By.XPATH, "//input[@name='input-0']").send_keys(applicant.id_card.path) # upload ID
        driver.find_element(By.XPATH, "//input[@name='input-1']").send_keys(applicant.birth_certificate.path) # upload bith certificate 

        next_btn = driver.find_element(By.CSS_SELECTOR, ".text-right")
        next_btn.click()


        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.custom-control:nth-child(3) > label:nth-child(2)"))).click() # click on the checkbox to confirm the information


        
        next_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.col-md-2:nth-child(3) > button:nth-child(1)")))

        next_btn.click()

        # select the payment method
        if applicant.payment_method == 'cbe':
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.types:nth-child(3)"))).click()
        elif applicant.payment_method == 'tele':
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.types:nth-child(4)"))).click()
        else:
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.types:nth-child(2)"))).click()
        

        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.custom-control:nth-child(4) > label:nth-child(2)"))).click() # click on the checkbox to confirm payment option

        next_btn.click()

        app_no = driver.find_element(By.CSS_SELECTOR, 'li.list-group-item:nth-child(6) > strong:nth-child(2)').text
        order_no = driver.find_element(By.CSS_SELECTOR, 'ul.list-group:nth-child(2) > li:nth-child(3) > span:nth-child(2)').text
        payment_option = driver.find_element(By.CSS_SELECTOR, 'ul.list-group:nth-child(2) > li:nth-child(2) > span:nth-child(2)').text
        # print(f"Application Number: {app_no.text}")
        # print(f"Payment Option: {payment_option.text}")
        # print(f"Order Number: {order_no.text}")
        driver.quit()
        from django.utils import timezone
        return {
            "app_no": app_no,
            "order_no": order_no,
            "payment_option": payment_option,
            "submitted_at": timezone.now(),
        }
    finally:
        driver.quit()
    
    # stop = timeit.default_timer()
    # print(f"Time taken: {stop - start} seconds")


