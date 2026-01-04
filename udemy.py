#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Udemy Bot V19: The Final Click (Fixes Checkout Button)
"""

import os
import time
import argparse
import sys
from colorama import Fore, Style, init
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

init(autoreset=True)

class UdemyBot:
    def __init__(self, profile_path):
        self.profile_path = profile_path
        self.driver = None

    def start_driver(self):
        if self.driver is not None: return
        print(f"{Fore.YELLOW}[*] Opening Browser...{Style.RESET_ALL}")
        options = uc.ChromeOptions()
        options.add_argument(f"--user-data-dir={self.profile_path}")
        options.add_argument("--no-first-run")
        options.add_argument("--no-service-autorun")
        options.add_argument("--password-store=basic")
        try:
            # Force version 142
            self.driver = uc.Chrome(options=options, version_main=142)
            self.driver.set_page_load_timeout(30)
            self.driver.implicitly_wait(5)
        except Exception as e:
            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")
            sys.exit(1)

    def close_driver(self):
        if self.driver:
            try: self.driver.quit()
            except: pass
            self.driver = None

    def safe_click(self, element):
        try:
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            time.sleep(0.5)
            self.driver.execute_script("arguments[0].click();", element)
        except: pass

    def manual_login(self):
        self.start_driver()
        print(f"{Fore.MAGENTA}=== LOGIN MODE ==={Style.RESET_ALL}")
        try:
            self.driver.get("https://www.udemy.com/join/login-popup/")
            input("Login then press ENTER...")
            print(f"{Fore.GREEN}[+] Session Saved.{Style.RESET_ALL}")
        except: pass
        self.close_driver()

    # ==========================================
    # SMART SCRAPER (V18 Logic - Working Well)
    # ==========================================
    def scrape_discudemy(self, start_page=1, end_page=2):
        self.start_driver()
        print(f"{Fore.CYAN}[+] Scraping Discudemy/Couponami (Page {start_page}-{end_page})...{Style.RESET_ALL}")
        
        post_links = []
        final_links = []
        base = "https://www.discudemy.com/all"
        
        for i in range(start_page, end_page + 1):
            print(f"    -> Scanning Page {i}...")
            try:
                self.driver.get(f"{base}/{i}")
                time.sleep(2.5)
                all_tags = self.driver.find_elements(By.TAG_NAME, "a")
                for tag in all_tags:
                    href = tag.get_attribute('href')
                    if not href: continue
                    if any(x in href for x in ['/category/', '/tag/', '/language/', '/login', '/register', 'google.com', 'facebook.com']): continue
                    if "discudemy.com" in href or "couponami.com" in href:
                        path_parts = href.rstrip('/').split('/')
                        if len(path_parts) > 4 and href not in post_links:
                            if f"/all/{i}" not in href and f"/all/{i+1}" not in href:
                                post_links.append(href)
            except: pass

        print(f"{Fore.CYAN}    -> Found {len(post_links)} potential posts.{Style.RESET_ALL}")

        for idx, link in enumerate(post_links):
            print(f"[{idx+1}/{len(post_links)}] Processing...", end="\r")
            try:
                self.driver.get(link)
                time.sleep(1.5)
                
                # Direct check
                if "udemy.com/course" in self.driver.page_source:
                    u_tags = self.driver.find_elements(By.XPATH, "//a[contains(@href, 'udemy.com/course')]")
                    found_here = False
                    for u in u_tags:
                        h = u.get_attribute('href')
                        if "couponCode" in h:
                            final_links.append(h)
                            found_here = True
                            break
                    if found_here: continue

                # Redirect check
                go_link = None
                try:
                    go_element = self.driver.find_element(By.XPATH, "//a[contains(@href, '/go/')]")
                    go_link = go_element.get_attribute('href')
                except: pass

                if go_link:
                    self.driver.get(go_link)
                    time.sleep(2.5)
                    curr = self.driver.current_url
                    if "udemy.com/course" in curr and "couponCode" in curr:
                        final_links.append(curr)
                    else:
                        u_tags = self.driver.find_elements(By.XPATH, "//a[contains(@href, 'udemy.com/course')]")
                        for u in u_tags:
                            h = u.get_attribute('href')
                            if "couponCode" in h:
                                final_links.append(h)
                                break
            except: pass

        final_links = list(set(final_links))
        print(f"\n{Fore.GREEN}[+] Result: {len(final_links)} valid coupons.{Style.RESET_ALL}")
        return final_links

    def enroll(self, links):
        if not links: return
        self.start_driver()
        print(f"{Fore.CYAN}[+] Enrolling...{Style.RESET_ALL}")
        
        try: self.driver.get("https://www.udemy.com/")
        except: pass
        time.sleep(2)

        count = 0
        
        for url in links:
            try:
                self.driver.get(url)
                time.sleep(2)
                
                try: self.driver.find_element(By.ID, "onetrust-accept-btn-handler").click()
                except: pass

                # 1. FIND BUTTON
                enroll_btn = None
                selectors = [
                    (By.CSS_SELECTOR, "[data-purpose='buy-this-course-button']"),
                    (By.CSS_SELECTOR, "[data-purpose='add-to-cart']"),
                    (By.XPATH, "//button[contains(., 'Ajouter')]"),
                    (By.XPATH, "//button[contains(., \"S'inscrire\")]"),
                    (By.XPATH, "//button[contains(., 'Enroll')]")
                ]
                for by, val in selectors:
                    try:
                        enroll_btn = self.driver.find_element(by, val)
                        if enroll_btn: break
                    except: pass

                if not enroll_btn:
                    print(f"{Fore.YELLOW}[No Button/Owned] {url}{Style.RESET_ALL}")
                    continue

                self.safe_click(enroll_btn)
                time.sleep(2)

                # 2. CART LOGIC
                if "panier" in self.driver.page_source.lower() or "cart" in self.driver.current_url:
                    if "cart" not in self.driver.current_url:
                         self.driver.get("https://www.udemy.com/cart/")
                         time.sleep(2)
                    
                    try:
                        cout_btn = self.driver.find_element(By.CSS_SELECTOR, "[data-purpose='shopping-cart-checkout']")
                        self.safe_click(cout_btn)
                        time.sleep(3)
                    except: pass

                # 3. CHECKOUT LOGIC (THE FIX)
                if "/checkout" in self.driver.current_url:
                    print(f"{Fore.CYAN}   -> Checkout...{Style.RESET_ALL}")
                    found = False
                    
                    # We try multiple times with multiple selectors
                    for _ in range(8):
                        checkout_selectors = [
                            # Official ID
                            (By.CSS_SELECTOR, "button[data-purpose='checkout-submit-button']"),
                            # French Text (Exact match from your screenshot)
                            (By.XPATH, "//button[contains(., \"S'inscrire dès maintenant\")]"),
                            # English Text
                            (By.XPATH, "//button[contains(., 'Enroll now')]"),
                            # Generic Submit Class
                            (By.CSS_SELECTOR, ".checkout-submit-button")
                        ]
                        
                        for by, val in checkout_selectors:
                            try:
                                btn = self.driver.find_element(by, val)
                                self.safe_click(btn)
                                found = True
                                break # Break inner selector loop
                            except: pass
                        
                        if found: break # Break retry loop
                        time.sleep(1)
                    
                    if not found:
                        print(f"{Fore.RED}   -> Checkout button missing.{Style.RESET_ALL}")
                        continue

                # 4. VERIFY
                verified = False
                start_w = time.time()
                while time.time() - start_w < 15:
                    u = self.driver.current_url
                    if "/success/" in u or "/course-dashboard/" in u or "/learn/" in u:
                        verified = True
                        break
                    time.sleep(1)
                
                if verified:
                    print(f"{Fore.GREEN}[SUCCESS] Enrolled!{Style.RESET_ALL}")
                    count += 1
                else:
                    print(f"{Fore.RED}[Fail] Verification timed out.{Style.RESET_ALL}")

            except TimeoutException:
                print(f"{Fore.RED}[Timeout] Skip.{Style.RESET_ALL}")
            except Exception: pass

        print(f"{Fore.GREEN}[DONE] Enrolled in {count} courses.{Style.RESET_ALL}")
        self.close_driver()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--setup', action='store_true')
    parser.add_argument('--enroll', action='store_true')
    parser.add_argument('--start', type=int, default=1)
    parser.add_argument('--end', type=int, default=2)
    args = parser.parse_args()

    bot = UdemyBot(os.path.join(os.getcwd(), "udemy_secure_profile"))

    if args.setup: bot.manual_login()
    elif args.enroll:
        links = bot.scrape_discudemy(args.start, args.end)
        if links: bot.enroll(links)
        else: print("No links.")
    else: print("Use --enroll")

if __name__ == "__main__":
    main()