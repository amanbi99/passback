from selenium import webdriver
# from seleniumwire import webdriver as seleniumwire_webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from random import choice

# import timeit

def run_selenium_for_applicant(applicant, driver=None, wait=None, proxy_url=None, probe=False):


    # start = timeit.default_timer()
    # user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36"

    # user_agent_list = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36",
    #                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36 Edg/134.0.3124.85",
    #                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:136.0) Gecko/20100101 Firefox/136.0",
    #                    #"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36 OPR/118.0.0.0",

                       
    # )
    # if driver_type == 'firefox':
    #     service = FirefoxService(executable_path="C:\\webdrivers\\firefox\\geckodriver.exe")
    #     options = webdriver.FirefoxOptions()
    #     options.add_argument("-profile")
    #     options.add_argument(f'C:\\webdrivers\\fprofiles\\{fprofile}')  # Use the specified Firefox profile
        
    #     #options.add_argument(f"--proxy-server=127.0.0.1:3128")
    #     #options.set_preference("general.useragent.override", choice(user_agents))
    #     # options.set_preference("browser.cache.disk.enable", False)
    #     # options.set_preference("browser.cache.memory.enable", False)
    #     # options.set_preference("browser.cache.offline.enable", False)
    #     # options.set_preference("network.http.use-cache", False)
    #     #options.add_argument("-private-window")
    #     #options.add_argument("--disable-web-security")
    #     options.add_argument("--headless")
    #     #options.set_preference("browser.display.use_document_fonts", 0)
    #     #options.set_preference("permissions.default.image", 2)
    #     driver = webdriver.Firefox(service=service, options=options)
    # else:
    #     service = ChromeService(executable_path="C:\\webdrivers\\chromedriver-win64\\chromedriver.exe")
    #     options = webdriver.ChromeOptions()
    #     if probe:
    #         options.add_argument("--headless=new")
    #         options.add_argument(f"--user-data-dir=C:\\webdrivers\\cprofiles\\{cprofile}")
    #     else:
    #         #options.add_argument("--start-maximized")
    #         options.add_argument("--headless=new")
    #     options.add_argument("--disable-gpu")
    #     options.add_argument("--window-size=1920,1080")
    #     #options.add_argument("--disable-cache")
    #     #options.add_argument("--incognito")
    #     options.add_argument(f"--user-agent={choice(user_agent_list)}")
    #     #options.add_argument(f"--user-agent={user_agent}")
    #     #options.add_argument("--disable-web-security")
    #     #options.add_experimental_option("detach", True)
        
    #     options.add_argument("--disable-extensions")
    #     options.add_argument("--disable-background-networking")

    #     # options.add_argument("--disable-add-to-shelf")
    #     # options.add_argument("--disable-background-timer-throttling")
    #     # options.add_argument("--disable-backgrounding-occluded-windows")
    #     # options.add_argument("--disable-breakpad")
    #     # options.add_argument("--disable-checker-imaging")
    #     # options.add_argument("--disable-client-side-phishing-detection")
    #     # options.add_argument("--disable-component-extensions-with-background-pages")
    #     # options.add_argument("--disable-datasaver-prompt")

    #     # options.add_argument("--disable-default-apps")
    #     # options.add_argument("--disable-desktop-notifications")
    #     # options.add_argument("--disable-dev-shm-usage")
    #     # options.add_argument("--disable-domain-reliability")
    #     # options.add_argument("--disable-features=TranslateUI,BlinkGenPropertyTrees")
    #     # options.add_argument("--disable-hang-monitor")
    #     # options.add_argument("--disable-infobars")
    #     # options.add_argument("--disable-ipc-flooding-protection")

    #     # options.add_argument("--disable-logging")
    #     # options.add_argument("--disable-notifications")
    #     # options.add_argument("--disable-renderer-backgrounding")
    #     # options.add_argument("--disable-sync")
    #     # options.add_argument("--no-first-run")
    #     # options.add_argument("--no-sandbox")



    #     # options.add_experimental_option("prefs", {"profile.managed_default_content_settings.images":2,
    #     #  "profile.default_content_setting_values.notifications":2,
    #     #  "profile.managed_default_content_settings.stylesheets":2,
    #     #  "profile.managed_default_content_settings.cookies":2,
    #     #  "profile.managed_default_content_settings.javascript":1,
    #     #  "profile.managed_default_content_settings.plugins":1,
    #     #  "profile.managed_default_content_settings.popups":2,
    #     #  "profile.managed_default_content_settings.geolocation":2,
    #     #  "profile.managed_default_content_settings.media_stream":2,})
    #     if proxy_url:
           
    #         options.add_argument(f"--proxy-server={proxy_url}")
            
        
    #     driver = webdriver.Chrome(service=service, options=options)

        
        
        

    
    try:
        driver.delete_all_cookies()

        driver.get("https://www.ethiopianpassportservices.gov.et/request-appointment")
        #driver.get('http://httpbin.org/ip') # for testing proxy, should return the IP address of the proxy server
        driver.find_element(By.CSS_SELECTOR, "#request-an-appointment > div > div > div > div.rtf.request.my-3 > div:nth-child(7) > div > label").click() # click on the checkbox to accept terms and conditions
        driver.find_element(By.CSS_SELECTOR, "#request-an-appointment > div > div > div > div.row.align-center.vertical-margin-2 > div > div > div > a").click() # start the appointment process
        driver.find_element(By.CSS_SELECTOR, "#request-an-appointment > div > div > div > div.row.align-center.vertical-margin-2 > div > div > a:nth-child(1)").click() # click on the first option for appointment type / new passport
    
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


        # Site/Location selections
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div:nth-child(1) > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > form > div > div.col-md-4 > div:nth-child(1) > div > select")))).select_by_visible_text(region_select[applicant.site])
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div:nth-child(1) > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > form > div > div.col-md-4 > div:nth-child(2) > div > select")))).select_by_visible_text(applicant.site)
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div:nth-child(1) > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > form > div > div.col-md-4 > div:nth-child(3) > div > select")))).select_by_index(1)
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div:nth-child(1) > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > form > div > div.col-md-4 > div:nth-child(4) > div > select")))).select_by_index(1)

        next_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div:nth-child(4) > div:nth-child(2) > div.col-sm-9 > div > div.col-md-2.next-button > button')))
        next_btn.click()

        # check if the calendar is displayed !!!!!!!!!!

        
        # check if there are any enabled days in current month
        # if not go to next month
        # the following code wont cycle through years, it will only go to next month if there are no enabled days in current month, might need to be improved later
        cal_next = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '#chooseAppointments > div > div.react-calendar__navigation > button.react-calendar__navigation__arrow.react-calendar__navigation__next-button')))
        if probe:
            #driver.quit()
            return True # if probe is True, return True after checking the calendar
        for _ in range(6):
            days = [d for d in driver.find_elements(By.CLASS_NAME, 'react-calendar__month-view__days__day') if d.is_enabled()]
            if days:
                choice(days).click() # select the random enabled day in the current month
                break
            cal_next.click() # go to next month if no enabled days in current month
              
        #wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'btn_select'))).click() #select first time slot
        wait.until(EC.element_to_be_clickable(choice(driver.find_elements(By.CLASS_NAME, 'btn_select')))).click() # select the random time slot
        next_btn.click()



        # fill in the applicant details
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(1) > div:nth-child(1) > div > input")))
        driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(1) > div:nth-child(1) > div > input").send_keys(applicant.first_name.upper()) # fill in the first name
        driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(1) > div:nth-child(2) > div > input").send_keys(applicant.middle_name.upper()) # fill in the middle name
        driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(1) > div:nth-child(3) > div > input").send_keys(applicant.last_name.upper()) # fill in the last name
        driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(2) > div:nth-child(1) > div > input").send_keys(applicant.geez_first_name) # fill in the first name in geez
        driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(2) > div:nth-child(2) > div > input").send_keys(applicant.geez_middle_name) # fill in the middle name in geez
        driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(2) > div:nth-child(3) > div > input").send_keys(applicant.geez_last_name) # fill in the last name in geez
        driver.find_element(By.ID, "date-picker-dialog").send_keys(applicant.birth_date.strftime('%m/%d/%Y'))  # fill in the date of birth
        driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(3) > div:nth-child(1) > div > div > div > input").send_keys(applicant.phone_number)   # fill in the phone number
        driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(3) > div:nth-child(3) > div > input").send_keys(applicant.birth_place) # fill in the place of birth
        if applicant.birth_certificate_number:
            driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(3) > div:nth-child(4) > div > input").send_keys(applicant.birth_certificate_number) # fill in the birth certificate number
        Select(driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(5) > div:nth-child(3) > div > select")).select_by_visible_text(applicant.gender) # select gender
        Select(driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(5) > div:nth-child(4) > div > select")).select_by_visible_text(applicant.marital_status) # select marital status
        if applicant.under_18:
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > div > form > div:nth-child(7) > div:nth-child(3) > div > label'))).click() # under 18 checkbox
        

        next_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > div > div.MuiGrid-root.MuiGrid-item.MuiGrid-grid-xs-1 > button')))
        next_btn.click()

        # fill in the address details
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > form > div:nth-child(1) > div:nth-child(1) > div > select")))).select_by_visible_text(applicant.address_region) # select address region
        driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > form > div:nth-child(1) > div:nth-child(2) > div > input").send_keys(applicant.address_city.upper()) # Adress city
        next_btn.click()
        next_btn.click()

        # fill in the passport details
        Select(wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > form > div > div:nth-child(1) > div > div > select")))).select_by_visible_text(f"{applicant.passport_size} Pages") # select passport size

        next_btn.click()

        # upload the required documents
        if applicant.under_18:
            wait.until(EC.presence_of_element_located((By.ID, "9"))).send_keys(applicant.id_card.path) # upload ID
        else:
            wait.until(EC.presence_of_element_located((By.ID, "11"))).send_keys(applicant.id_card.path) # upload ID
        wait.until(EC.presence_of_element_located((By.ID, "10"))).send_keys(applicant.birth_certificate.path) # upload bith certificate 

        next_btn = driver.find_element(By.CSS_SELECTOR, "#root > div:nth-child(4) > div > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(2) > div > p > div > div > form > div:nth-child(4) > div.col > button")
        next_btn.click()


        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div:nth-child(1) > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > blockquote > div > label"))).click() # click on the checkbox to confirm the information


        
        next_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div:nth-child(2) > div.col-sm-9 > div > div.col-md-2.next-button > button")))

        next_btn.click()

        # select the payment method
        if applicant.payment_method == 'cbe':
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div:nth-child(1) > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(1) > div.col-md-7 > div > article > div.card-body > div > div:nth-child(3) > div"))).click()
        elif applicant.payment_method == 'tele':
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div:nth-child(1) > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(1) > div.col-md-7 > div > article > div.card-body > div > div:nth-child(4) > div"))).click()
        else:
            wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div:nth-child(1) > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div:nth-child(1) > div.col-md-7 > div > article > div.card-body > div > div:nth-child(2) > div"))).click()
        

        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "#root > div:nth-child(4) > div:nth-child(1) > div.col-lg-9 > div > div.fade.tab-pane.active.show > div > div > div.custom-control.custom-checkbox > label"))).click() # click on the checkbox to confirm payment option

        next_btn.click()

        app_no = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '#section-to-print > div:nth-child(2) > div.col-md-4.order-md-2.mb-4.mt-5 > ul:nth-child(1) > li:nth-child(6) > strong'))).text
        order_no = driver.find_element(By.CSS_SELECTOR, '#section-to-print > div:nth-child(2) > div.col-md-4.order-md-2.mb-4.mt-5 > ul:nth-child(2) > li:nth-child(3) > span').text
        payment_option = driver.find_element(By.CSS_SELECTOR, '#section-to-print > div:nth-child(2) > div.col-md-4.order-md-2.mb-4.mt-5 > ul:nth-child(2) > li:nth-child(2) > span').text
        # print(f"Application Number: {app_no.text}")
        # print(f"Payment Option: {payment_option.text}")
        # print(f"Order Number: {order_no.text}")
        #driver.quit()
        #print(f"Application Number: {app_no} submitted successfully")
        from django.utils import timezone
        return {
            "app_no": app_no,
            "order_no": order_no,
            "payment_option": payment_option,
            "submitted_at": timezone.now(),
        }
    finally:
        #driver.quit()
        pass
        
        
    
    # stop = timeit.default_timer()
    # print(f"Time taken: {stop - start} seconds")


