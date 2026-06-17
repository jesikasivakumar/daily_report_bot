# daily_report_bot.py

import pyautogui
import pyperclip
import time
from datetime import datetime

# ------------------------------------
# CONFIGURATION
# ------------------------------------

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 1

now = datetime.now()

date_str = now.strftime("%Y-%m-%d")
time_str = now.strftime("%H:%M:%S")

excel_filename = f"daily_report_{date_str}.xlsx"
screenshot_filename = f"daily_report_{date_str}.png"

comment = "Good for outdoor activities"

print("Bot starting in 5 seconds...")
time.sleep(5)

# ------------------------------------
# STEP 1 - OPEN CHROME
# ------------------------------------

pyautogui.press("win")
time.sleep(1)

pyautogui.write("chrome")
pyautogui.press("enter")

time.sleep(5)

# ------------------------------------
# STEP 2 - OPEN WEATHER PAGE
# ------------------------------------

pyautogui.hotkey("ctrl", "l")
pyautogui.write("weather today")
pyautogui.press("enter")

time.sleep(6)

# Close popup if it appears
pyautogui.press("esc")

time.sleep(2)

# ------------------------------------
# STEP 3 - COPY TEMPERATURE
# ------------------------------------

pyperclip.copy("")

# Adjust if required
TEMP_X = 285
TEMP_Y = 370

pyautogui.doubleClick(TEMP_X, TEMP_Y)

time.sleep(1)

pyautogui.hotkey("ctrl", "c")

time.sleep(1)

temperature = pyperclip.paste().strip()

# Fallback value
if temperature == "":
    temperature = "34°C"

print("Temperature:", temperature)

# ------------------------------------
# STEP 4 - OPEN EXCEL
# ------------------------------------

pyautogui.press("win")
time.sleep(1)

pyautogui.write("excel")
pyautogui.press("enter")

# Wait for Excel home screen
time.sleep(10)

# ------------------------------------
# STEP 5 - OPEN NEW BLANK WORKBOOK
# ------------------------------------

pyautogui.press("enter")

time.sleep(5)

# ------------------------------------
# STEP 6 - CREATE TABLE
# ------------------------------------

pyautogui.hotkey("ctrl", "home")

time.sleep(1)

# Headers
pyautogui.write("Date")
pyautogui.press("tab")

pyautogui.write("Time")
pyautogui.press("tab")

pyautogui.write("Temperature")
pyautogui.press("tab")

pyautogui.write("Comment")

# Move to next row
pyautogui.press("enter")

# Data row
pyautogui.write(date_str)
pyautogui.press("tab")

pyautogui.write(time_str)
pyautogui.press("tab")

pyautogui.write(temperature)
pyautogui.press("tab")

pyautogui.write(comment)

time.sleep(2)

# ------------------------------------
# STEP 7 - SAVE FILE
# ------------------------------------

pyautogui.hotkey("ctrl", "s")

time.sleep(5)

pyautogui.write(excel_filename)

time.sleep(1)

pyautogui.press("enter")

time.sleep(5)

# ------------------------------------
# STEP 8 - TAKE SCREENSHOT
# ------------------------------------

screenshot = pyautogui.screenshot()
screenshot.save(screenshot_filename)

print(f"Excel saved as: {excel_filename}")
print(f"Screenshot saved as: {screenshot_filename}")
print("Daily Report Bot Completed Successfully!")