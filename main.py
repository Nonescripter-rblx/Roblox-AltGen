from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time, random

words = [
    "Aqua", "Sand", "Edge", "Sky", "Fly", "Pro", "Play",
    "Owl", "Ray", "Bee", "Red", "Space", "Bat", "Into", "Pad",
    "Mint", "Star", "Scaf", "Seed", "Rock", "Happy", "Piano", "Cat",
    "Dog", "Fish", "Moon", "Sun", "Tree", "Leaf", "Fire", "Ice",
    "Wind", "Cloud", "Wave", "Storm", "Light", "Dark", "Bold", "Swift",
    "Brave", "Clever", "Fierce", "Gentle", "Mighty", "Nimble", "Quick", "Sly",
    "Wise", "Zesty", "Jolt", "Buzz", "Zap", "Vibe", "Glow", "Blaze", "Frost", "Gale",
    "Haze", "Lush", "Moss", "Puff", "Quill", "Rift", "Sage", "Thorn", "Vale", "Wisp",
    "Zeal", "Bolt", "Chill", "Dusk", "Ember", "Flare", "Glim", "Hush", "Jade", "Keen",
    "Lace", "Muse", "Nook", "Opal", "Plume", "Quake", "Rove", "Swoop", "Tide", "Vast",
    "Wane", "Yarn", "Zing"
]

def generate_random_name():
    while True:
        name = ''.join(random.sample(words, 4))
        number = str(random.randint(0, 999)).zfill(3)
        username = f"{name}{number}"
        if len(username) <= 20:
            return username

username = generate_random_name()
password = generate_random_name()
print(f"{username} | {password}")

chrome_options = Options()
chrome_options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
driver.get("https://www.roblox.com/signup")

time.sleep(3)

try:
    driver.find_element(By.ID, "MonthDropdown").send_keys("1")
    driver.find_element(By.ID, "DayDropdown").send_keys("1")
    driver.find_element(By.ID, "YearDropdown").send_keys("2000")
except Exception as e:
    print("Birthday input error:", e)

try:
    user_box = driver.find_element(By.ID, "signup-username")
    user_box.clear()
    user_box.send_keys(username)
except Exception as e:
    print("Username input error:", e)

try:
    pass_box = driver.find_element(By.ID, "signup-password")
    pass_box.clear()
    pass_box.send_keys(password)
except Exception as e:
    print("Password input error:", e)

try:
    driver.find_element(By.ID, "signup-button").click()
except Exception as e:
    print("Sign up button error:", e)

try:
    driver.find_element(By.ID, "compliance-privacy-policy-2").click()
except Exception as e:
    print("Privacy policy click error:", e)

try:
    driver.find_element(By.ID, "signup-agreements-button").click()
except Exception as e:
    print("Final agreement click error:", e)

while True:
    try:
        driver.find_element(By.CSS_SELECTOR, "#nav-settings")
        print("Account created successfully.")
        with open("roblox_accounts.txt", "a") as file:
            file.write(f"{username} | {password}\n")
        print("Account saved to file.")
        break
    except:
        print("Waiting for #nav-settings to appear...")
        time.sleep(2)
