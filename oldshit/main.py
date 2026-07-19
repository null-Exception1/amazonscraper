from funcs import chet
from selenium import webdriver
from selenium_stealth import stealth
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import json
options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
d = webdriver.Chrome(options=options)
gipeeti = chet(d)
gipeeti.init()
with open('data.json','r') as f:
    s = json.load(f)
total = []

# Iterate over the list in chunks of 25, handling the last chunk if it's smaller
for i in range(0, len(s), 50):
    chunk = s[i:i+50]  # Get the current chunk
    # Convert the chunk to JSON string
    chunk_json = json.dumps(chunk)
    # Prepare the prompt
    h = f"{chunk_json} SUMMARIZE THE TITLES OF THE LAPTOPS AND DISPLAY THIS IN JSON ENCODED FORMAT AND GIVE IT TO ME SO I CAN DECODE IT DO NOT WRITE ANYTHING EXTRA PLEASE JUST GIVE ME THE JSON ALONE" \
        "Name:\nGPU (In series number):\nRAM (in GBs):\nCPU:\nMemory (in Terabytes integer):\nPrice (Integer):\n"
    # Replace newlines with spaces if needed
    prompt = h.replace('\n', ' ')

    print(prompt)

    # Assuming gipeeti.ask_chatgpt is your function to query GPT
    the_reply = gipeeti.ask_chatgpt(prompt)

    # Parse the reply JSON
    try:
        the_reply_json = json.loads(the_reply)
        total.append(the_reply_json)
        print(the_reply_json)
    except json.JSONDecodeError:
        print("Failed to decode JSON response:", the_reply)

print(total)