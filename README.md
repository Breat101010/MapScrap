# 📍 G-MAPS LEAD HUNTER | Automated Lead Generation Bot

### 🚀 Overview
**G-Maps Lead Hunter** is a Python automation tool designed to extract business contact details from Google Maps. Unlike simple scrapers, this bot uses **Playwright** to handle dynamic content, infinite scrolling, and lazy-loading lists, ensuring maximum data extraction.

This tool is perfect for marketing agencies needing to generate B2B leads (e.g., "Gyms in New York" or "Plumbers in London") and export them directly to CSV.

---

### 📸 Proof of Concept
![Lead Hunter Demo](scraper_screenshot.png)
*(Note: Replace this text with your actual screenshot after uploading)*

---

### ⚡ Key Features
* **Infinite Scroll Engine:** Automatically scrolls through thousands of results to trigger Google's lazy-loading.
* **Smart Extraction:** Captures Business Name, Phone Number, and Address.
* **CSV Export:** Instantly saves data to a clean, Excel-ready CSV file.
* **Stealth Mode:** Uses a real browser instance (Chromium) to mimic human behavior and avoid detection.

### 🛠️ Tech Stack
* **Core Logic:** `Python 3.10+`
* **Automation:** `Playwright` (Wait-for-selector & Event handling)
* **Data Processing:** `Pandas` (Dataframe management)

---

### 💻 How to Run This Tool

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR-USERNAME/gmaps-lead-hunter.git](https://github.com/YOUR-USERNAME/gmaps-lead-hunter.git)
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    playwright install chromium
    ```
3.  **Run the bot:**
    ```bash
    python maps_scraper.py
    ```

---

### ⚠️ Disclaimer
This tool is for **educational purposes only**. Please respect Google's Terms of Service and scraping policies.

### 👨‍💻 Author
**Lee-Roy B.**
*Python Automation Specialist*
* [LinkedIn Profile](https://www.linkedin.com/in/lee-roy-chimuka)