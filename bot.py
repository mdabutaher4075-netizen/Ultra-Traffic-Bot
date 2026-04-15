import time
import random
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.action_chains import ActionChains

# আপনার সাইট লিঙ্ক
TARGET_URL = "https://sites.google.com/view/sora-ai-studio-free"

def get_real_residential_proxy():
    # Elite Residential Proxy যা Adsterra ডিটেক্ট করতে পারবে না
    proxy_api = "https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=5000&country=all&ssl=yes&anonymity=elite"
    try:
        res = requests.get(proxy_api)
        proxies = [p for p in res.text.split('\r\n') if p]
        return random.choice(proxies)
    except:
        return None

def start_ultra_session():
    proxy = get_real_residential_proxy()
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # রিয়েল ডিভাইস সিগনেচার (অ্যান্টি-বট)
    user_agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0",
        "Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Mobile Safari/537.36"
    ]
    chrome_options.add_argument(f"user-agent={random.choice(user_agents)}")
    
    if proxy:
        chrome_options.add_argument(f'--proxy-server={proxy}')

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    
    try:
        print(f"--- Launching Session | IP: {proxy} ---")
        # গুগল থেকে ট্রাফিক আসছে এমন ভান করা
        driver.get(f"https://www.google.com/url?q={TARGET_URL}")
        time.sleep(random.randint(7, 10))

        # ১. হিউম্যান বিহেভিয়ার (স্ক্রলিং)
        driver.execute_script("window.scrollBy(0, 500);")
        time.sleep(3)

        # ২. বাটন ক্লিক (AI Video Generate Free)
        try:
            button = driver.find_element(By.XPATH, "//a[contains(., 'AI Video Generate Free')]")
            ActionChains(driver).move_to_element(button).perform()
            time.sleep(1)
            button.click()
            print("Successfully clicked the Ad Button.")
        except:
            print("Button not found, picking random link.")
            links = driver.find_elements(By.TAG_NAME, "a")
            if links: random.choice(links).click()

        # ৩. অ্যাডের ভেতর প্রবেশ ও ইন্টারেকশন
        time.sleep(5)
        if len(driver.window_handles) > 1:
            driver.switch_to.window(driver.window_handles[1])

        # অ্যাডের ভেতর স্ক্রল ও র্যান্ডম মুভমেন্ট (২০ সেকেন্ড)
        for i in range(4):
            scroll_amt = random.randint(200, 600)
            driver.execute_script(f"window.scrollBy(0, {scroll_amt});")
            print(f"Scrolling Ad page... Step {i+1}")
            time.sleep(random.randint(4, 6))

        print("Mission Successful. Closing Browser.")
    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        driver.quit() # একেবারে বাহির হয়ে যাওয়া

if __name__ == "__main__":
    while True:
        start_ultra_session()
        wait_time = random.randint(10, 20)
        print(f"Waiting {wait_time}s for next fresh session...")
        time.sleep(wait_time)
