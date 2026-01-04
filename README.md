# 🎓 Udemy Auto-Enroller & Scraper (V19) & Developed By: ANASSKH❤️


A powerful, intelligent Python bot that scrapes 100% OFF Udemy coupons from Discudemy/Couponami and automatically enrolls you in the courses.

It handles the new **Couponami rebranding**, bypasses Cloudflare checks, and features a **"Blind Enroller"** mode to ensure no free course is skipped.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Selenium](https://img.shields.io/badge/Selenium-Automation-green?style=for-the-badge&logo=selenium)

## ✨ Key Features

* **🆕 Couponami Support:** Updated to work with the new Discudemy layout and domain.
* **🧠 Smart Scraper:** Automatically filters out ads and irrelevant links, extracting only valid course coupons.
* **🚀 Anti-Freeze Logic:** Includes timeouts and "Eager" loading strategy to prevent the bot from getting stuck on heavy pages.
* **🖱️ Blind Enroller:** Skips complex price text checks (which often fail) and attempts to click "Enroll" buttons directly, verifying the price only in the cart (Safety Net).
* **🌍 Universal Language Support:** Works on both English and French Udemy interfaces.
* **🔧 Chrome 142 Fix:** Forced compatibility for specific Chrome driver versions to avoid session creation errors.

---

## 🛠️ Prerequisites

1.  **Google Chrome** installed on your machine.
2.  **Python 3.x** installed.
3.  **Internet Connection** (stable).

---

## 📦 Installation


1.  Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

---

## ⚙️ Usage

### Step 1: First Time Setup (Save Cookies)
Before running the bot for the first time, you need to log in to your Udemy account. The bot will save your session cookies so you don't have to log in again.

1.  Run the setup command:
    ```bash
    python udemy.py --setup
    ```
2.  A Chrome window will open. **Log in to Udemy manually** (enter email/password).
3.  Once logged in successfully, go back to your terminal/CMD and press **ENTER**.
4.  The bot will save your profile in a folder named `udemy_secure_profile` and close.

### Step 2: Start Enrolling
Now you can start scraping and enrolling automatically.

**Basic Usage (Scrape first 2 pages):**
```bash
python udemy.py --enroll



Advanced Usage (Specify Page Range): If you want to scrape from page 1 to page 5:

Bash

python udemy.py --enroll --start 1 --end 5


❓ Troubleshooting
Q: The bot stops or freezes? A: The script has a 30-second timeout per page. If your internet is slow, it will skip that page and move to the next one automatically.

Q: I see "Session Not Created" error? A: Close all open Chrome windows and try again. The script is optimized for Chrome version 142+.

Q: It says "[Cart] Not Free"? A: This is a safety feature. If a coupon is expired and the price is not $0.00, the bot will detect it in the cart and abort the transaction to protect your wallet.


⚠️ Disclaimer
This script is for educational purposes only. The developer is not responsible for any misuse of this tool.