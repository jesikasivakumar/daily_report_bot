Daily Report Bot

Project Description

Daily Report Bot is a Python automation project developed using PyAutoGUI. The bot automates the process of collecting weather information, creating a report in Microsoft Excel, and saving the report along with a screenshot.

The automation performs the following tasks:

1. Opens Google Chrome.
2. Navigates to a weather webpage.
3. Retrieves the current temperature.
4. Opens Microsoft Excel.
5. Creates a new workbook.
6. Inserts the current date, time, temperature, and a comment into the worksheet.
7. Saves the workbook with the current date in the filename.
8. Takes a screenshot of the completed report.
9. Saves the screenshot for future reference.

---

Features

- Automated web navigation using PyAutoGUI
- Automatic date and time generation
- Weather data collection
- Automated Excel report generation
- Dynamic file naming using the current date
- Automatic screenshot capture
- Minimal user interaction required

---

Technologies Used

- Python 3.x
- PyAutoGUI
- Pyperclip
- Pillow
- Microsoft Excel
- Google Chrome

---

Requirements

Install the required libraries before running the program:

pip install pyautogui pyperclip pillow

---

Project Structure

daily_report_bot/
│
├── daily_report_bot.py
├── README.md
├── daily_report_YYYY-MM-DD.xlsx
└── daily_report_YYYY-MM-DD.png

---

How to Run

1. Open the project folder in VS Code.
2. Open Terminal.
3. Run the following command:

python daily_report_bot.py

4. The bot will automatically:
   - Open Chrome
   - Access the weather page
   - Collect temperature data
   - Open Excel
   - Generate the report
   - Save the Excel file
   - Capture and save a screenshot

---

Output

Excel Report

The generated Excel sheet contains:

Date| Time| Temperature| Comment
Current Date| Current Time| Current Temperature| Good for outdoor activities

Saved Files

daily_report_2026-06-17.xlsx
daily_report_2026-06-17.png

Future Improvements

- Support multiple weather websites
- Automatically extract weather conditions
- Email the generated report
- Store reports in a database
- Schedule daily automatic execution

Author

Jesika Shree Sivakumar

Electronics and Communication Engineering (ECE)
