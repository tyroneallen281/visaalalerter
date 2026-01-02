#!/usr/bin/env python3
"""
VFS Global Visa Appointment Checker
Automates the process of checking for available visa appointments in London
"""

import time
import random
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import undetected_chromedriver as uc
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class VFSAppointmentChecker:
    def __init__(self, email, password):
        self.email = email
        self.password = password
        self.driver = None
        self.wait = None

    def human_delay(self, min_seconds=1, max_seconds=3):
        """Random delay to mimic human behavior"""
        time.sleep(random.uniform(min_seconds, max_seconds))

    def human_type(self, element, text):
        """Type text with human-like delays"""
        for char in text:
            element.send_keys(char)
            time.sleep(random.uniform(0.05, 0.2))

    def random_mouse_movement(self):
        """Perform random mouse movements to appear human"""
        try:
            action = ActionChains(self.driver)
            for _ in range(random.randint(1, 3)):
                x_offset = random.randint(-100, 100)
                y_offset = random.randint(-100, 100)
                action.move_by_offset(x_offset, y_offset)
            action.perform()
            self.human_delay(0.5, 1.5)
        except Exception as e:
            print(f"Mouse movement error (non-critical): {e}")

    def setup_driver(self):
        """Initialize undetected Chrome driver with stealth options"""
        print("Setting up browser...")

        options = uc.ChromeOptions()

        # Basic browser settings
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_argument('--window-size=1920,1080')
        options.add_argument('--start-maximized')

        # Disable notifications and password manager
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.default_content_setting_values.notifications": 2
        }
        options.add_experimental_option("prefs", prefs)

        # Initialize undetected Chrome (it handles most stealth features automatically)
        self.driver = uc.Chrome(options=options, version_main=None)
        self.wait = WebDriverWait(self.driver, 20)

        # Additional stealth measures after initialization
        try:
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        except Exception as e:
            print(f"Note: Could not apply webdriver property override: {e}")

        print("Browser setup complete")

    def accept_cookies(self):
        """Accept cookie consent banner if present"""
        print("Checking for cookie consent banner...")

        try:
            # Common cookie banner selectors
            cookie_selectors = [
                "//button[contains(text(), 'Accept')]",
                "//button[contains(text(), 'accept')]",
                "//button[contains(text(), 'ACCEPT')]",
                "//button[contains(@id, 'accept')]",
                "//button[contains(@class, 'accept')]",
                "//a[contains(text(), 'Accept')]",
                "//div[contains(@class, 'cookie')]//button",
                "//button[contains(text(), 'Agree')]",
                "//button[contains(text(), 'OK')]"
            ]

            for selector in cookie_selectors:
                try:
                    cookie_button = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    if cookie_button:
                        self.human_delay(1, 2)
                        cookie_button.click()
                        print("Accepted cookies")
                        self.human_delay(2, 3)
                        return True
                except TimeoutException:
                    continue

            print("No cookie banner found (may have been accepted previously)")
            return True

        except Exception as e:
            print(f"Note: Could not find cookie banner - {e}")
            return True

    def navigate_to_login(self):
        """Navigate to the booking page and handle new tab for login"""
        print("Navigating to VFS Global booking page...")
        self.driver.get("https://visa.vfsglobal.com/gbr/en/prt/book-an-appointment")

        # Store the original window handle
        original_window = self.driver.current_window_handle

        # Wait for page to fully load (it's a Nuxt.js app with dynamic content)
        print("Waiting for page to load...")
        self.human_delay(5, 8)

        # Wait for the loading spinner to disappear
        try:
            WebDriverWait(self.driver, 20).until_not(
                EC.presence_of_element_located((By.ID, "nuxt-loading"))
            )
        except:
            pass  # Loading indicator might not be visible

        self.human_delay(2, 3)

        # Accept cookies if banner appears
        self.accept_cookies()

        self.human_delay(1, 2)

        # Look for and click the login/sign-in button that opens new tab
        print("Looking for login button...")
        login_link_selectors = [
            "//a[contains(text(), 'Sign In')]",
            "//a[contains(text(), 'Login')]",
            "//button[contains(text(), 'Sign In')]",
            "//button[contains(text(), 'Login')]",
            "//a[contains(@href, 'login')]",
            "//a[contains(@class, 'login')]"
        ]

        for selector in login_link_selectors:
            try:
                login_link = WebDriverWait(self.driver, 5).until(
                    EC.element_to_be_clickable((By.XPATH, selector))
                )
                if login_link:
                    print(f"Found login link using: {selector}")
                    self.human_delay(1, 2)
                    login_link.click()
                    print("Clicked login link")
                    break
            except TimeoutException:
                continue

        # Wait for new tab to open
        print("Waiting for login tab to open...")
        self.human_delay(3, 5)

        # Switch to the new tab
        try:
            WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)
            all_windows = self.driver.window_handles

            # Find the new window (not the original)
            for window in all_windows:
                if window != original_window:
                    self.driver.switch_to.window(window)
                    print(f"Switched to login tab: {self.driver.current_url}")
                    break

            # Wait for login page to load
            self.human_delay(3, 5)

            # Wait for loader to disappear on login page
            try:
                WebDriverWait(self.driver, 20).until_not(
                    EC.presence_of_element_located((By.ID, "loader"))
                )
            except:
                pass

            self.human_delay(2, 3)

        except TimeoutException:
            print("Warning: New tab did not open, continuing with current tab")
            pass

    def login(self):
        """Perform login with email and password"""
        print("Attempting to login...")

        try:
            # Take screenshot for debugging
            try:
                self.driver.save_screenshot("debug_before_login.png")
                print("Screenshot saved: debug_before_login.png")
            except:
                pass

            # Wait for login form to appear (multiple possible selectors)
            print("Waiting for login form to load...")

            email_field = None
            email_selectors = [
                (By.ID, "mat-input-0"),
                (By.NAME, "email"),
                (By.XPATH, "//input[@type='email']"),
                (By.XPATH, "//input[contains(@placeholder, 'email') or contains(@placeholder, 'Email')]"),
                (By.XPATH, "//input[@formcontrolname='email' or @formcontrolname='username']"),
                (By.CSS_SELECTOR, "input[type='email']"),
                (By.CSS_SELECTOR, "input[name='email']")
            ]

            for by_type, selector in email_selectors:
                try:
                    email_field = WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((by_type, selector))
                    )
                    if email_field:
                        print(f"Found email field using: {by_type}={selector}")
                        break
                except TimeoutException:
                    continue

            if not email_field:
                print("Error: Could not find email field with any selector")
                print(f"Current URL: {self.driver.current_url}")
                self.driver.save_screenshot("debug_login_failed.png")
                return False

            self.human_delay(1, 2)

            # Click and type email with human-like behavior
            email_field.click()
            self.human_delay(0.5, 1)
            self.human_type(email_field, self.email)
            print(f"Entered email: {self.email}")

            self.human_delay(1, 2)

            # Find and fill password field
            password_field = None
            password_selectors = [
                (By.ID, "mat-input-1"),
                (By.NAME, "password"),
                (By.XPATH, "//input[@type='password']"),
                (By.XPATH, "//input[contains(@placeholder, 'password') or contains(@placeholder, 'Password')]"),
                (By.XPATH, "//input[@formcontrolname='password']"),
                (By.CSS_SELECTOR, "input[type='password']")
            ]

            for by_type, selector in password_selectors:
                try:
                    password_field = self.driver.find_element(by_type, selector)
                    if password_field:
                        print(f"Found password field using: {by_type}={selector}")
                        break
                except NoSuchElementException:
                    continue

            if not password_field:
                print("Error: Could not find password field")
                return False

            password_field.click()
            self.human_delay(0.5, 1)
            self.human_type(password_field, self.password)
            print("Entered password")

            self.human_delay(1, 2)

            # Click login button
            login_button = None
            login_button_selectors = [
                (By.XPATH, "//button[@type='submit']"),
                (By.XPATH, "//button[contains(text(), 'Sign In') or contains(text(), 'Login') or contains(text(), 'Log In')]"),
                (By.XPATH, "//button[contains(@class, 'mat-button-base')]"),
                (By.CSS_SELECTOR, "button[type='submit']"),
                (By.XPATH, "//a[contains(text(), 'Sign In') or contains(text(), 'Login')]")
            ]

            for by_type, selector in login_button_selectors:
                try:
                    login_button = self.driver.find_element(by_type, selector)
                    if login_button:
                        print(f"Found login button using: {by_type}={selector}")
                        break
                except NoSuchElementException:
                    continue

            if not login_button:
                print("Warning: Could not find login button, trying Enter key")
                from selenium.webdriver.common.keys import Keys
                password_field.send_keys(Keys.RETURN)
            else:
                login_button.click()

            print("Submitted login form")
            self.human_delay(3, 5)

            return True

        except TimeoutException:
            print("Error: Login form elements not found within timeout")
            print(f"Current URL: {self.driver.current_url}")
            try:
                self.driver.save_screenshot("debug_timeout.png")
                print("Screenshot saved: debug_timeout.png")
            except:
                pass
            return False
        except Exception as e:
            print(f"Error during login: {e}")
            import traceback
            traceback.print_exc()
            return False

    def handle_otp(self):
        """Wait for user to enter OTP manually"""
        print("\n" + "="*60)
        print("OTP VERIFICATION REQUIRED")
        print("="*60)
        print("Please check your email for the OTP code")
        print("Enter the OTP in the browser window (login tab)")
        print("Waiting for OTP submission...")
        print("="*60 + "\n")

        try:
            current_url = self.driver.current_url
            print(f"Current page: {current_url}")

            # Wait for OTP field to appear
            otp_selectors = [
                "//input[@type='text' or @type='number' or contains(@placeholder, 'OTP') or contains(@id, 'otp')]",
                "//input[contains(@placeholder, 'code')]",
                "//input[contains(@name, 'otp')]",
                "//input[contains(@formcontrolname, 'otp')]"
            ]

            otp_field = None
            for selector in otp_selectors:
                try:
                    otp_field = WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((By.XPATH, selector))
                    )
                    if otp_field:
                        print(f"OTP field found using: {selector}")
                        break
                except TimeoutException:
                    continue

            if not otp_field:
                print("No OTP field found - checking if login was successful...")
                self.human_delay(3, 5)
                return True

            # Give user time to enter OTP
            print("OTP field detected. You have 120 seconds to enter the code...")

            # Wait for the user to submit (detected by page change or URL change)
            try:
                WebDriverWait(self.driver, 120).until(
                    EC.url_changes(current_url)
                )
                print("Page changed - OTP appears to have been submitted")
            except TimeoutException:
                print("No URL change detected - checking if we're logged in anyway...")

            self.human_delay(3, 5)
            print(f"New URL: {self.driver.current_url}")
            return True

        except TimeoutException:
            print("Timeout waiting for OTP")
            return False
        except Exception as e:
            print(f"Error during OTP handling: {e}")
            return False

    def select_london_location(self):
        """Select London as the appointment location"""
        print("Selecting London location...")

        try:
            # Look for location dropdown or selection
            location_selectors = [
                "//select[contains(@name, 'location') or contains(@id, 'location')]",
                "//mat-select[contains(@placeholder, 'location') or contains(@formcontrolname, 'location')]",
                "//div[contains(@class, 'location-select')]",
                "//button[contains(text(), 'Select') and contains(text(), 'Location')]"
            ]

            location_element = None
            for selector in location_selectors:
                try:
                    location_element = self.driver.find_element(By.XPATH, selector)
                    if location_element:
                        break
                except NoSuchElementException:
                    continue

            if location_element:
                self.human_delay(1, 2)
                location_element.click()
                self.human_delay(1, 2)

                # Look for London option
                london_option = self.driver.find_element(By.XPATH, "//mat-option[contains(text(), 'London')] | //option[contains(text(), 'London')]")
                london_option.click()
                print("Selected London location")
                self.human_delay(2, 3)
                return True
            else:
                print("Could not find location selector")
                return False

        except Exception as e:
            print(f"Error selecting location: {e}")
            return False

    def check_appointments(self):
        """Check for available appointments and return details"""
        print("Checking for available appointments...")

        try:
            print(f"Current tab: {self.driver.current_url}")

            # Navigate to appointment detail page
            print("Navigating to appointment booking page...")
            self.driver.get("https://visa.vfsglobal.com/gbr/en/prt/application-detail")
            self.human_delay(5, 8)

            # Wait for page to load
            try:
                WebDriverWait(self.driver, 20).until_not(
                    EC.presence_of_element_located((By.ID, "loader"))
                )
            except:
                pass

            self.human_delay(2, 3)

            # Look for available dates
            calendar_selectors = [
                "//button[contains(@class, 'mat-calendar-body-cell') and not(contains(@class, 'disabled'))]",
                "//td[contains(@class, 'available')]",
                "//div[contains(@class, 'available-date')]",
                "//span[contains(@class, 'available')]"
            ]

            available_dates = []
            for selector in calendar_selectors:
                try:
                    dates = self.driver.find_elements(By.XPATH, selector)
                    if dates:
                        available_dates = dates
                        break
                except NoSuchElementException:
                    continue

            if available_dates:
                print("\n" + "="*60)
                print("🎉 APPOINTMENTS AVAILABLE! 🎉")
                print("="*60)
                print(f"Found {len(available_dates)} available appointment slot(s)!")

                # Try to extract date information
                for i, date_elem in enumerate(available_dates[:5], 1):  # Show first 5
                    try:
                        date_text = date_elem.text or date_elem.get_attribute('aria-label') or f"Slot {i}"
                        print(f"  {i}. {date_text}")
                    except:
                        print(f"  {i}. Available slot detected")

                print("="*60)
                print("\nCheck the browser window to see available dates!")
                print("You can now manually book your preferred appointment.")
                return True
            else:
                print("No available appointments found")
                return False

        except Exception as e:
            print(f"Error checking appointments: {e}")
            import traceback
            traceback.print_exc()
            return False

    def monitor_appointments(self, interval_minutes=5, max_checks=None):
        """
        Continuously monitor for appointments

        Args:
            interval_minutes: Minutes to wait between checks (default: 5)
            max_checks: Maximum number of checks to perform (None = infinite)
        """
        print(f"\n{'='*60}")
        print("Starting continuous monitoring mode")
        print(f"Checking every {interval_minutes} minute(s)")
        if max_checks:
            print(f"Will perform {max_checks} checks")
        print(f"{'='*60}\n")

        check_count = 0

        while True:
            check_count += 1
            print(f"\n[Check #{check_count}] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

            found = self.check_appointments()

            if found:
                print("\n✅ Appointments found! Browser will stay open.")
                print("Monitor stopped - please book your appointment.")
                break

            if max_checks and check_count >= max_checks:
                print(f"\nReached maximum number of checks ({max_checks})")
                break

            wait_seconds = interval_minutes * 60
            print(f"\nNo appointments available. Waiting {interval_minutes} minute(s) before next check...")
            print(f"Next check at: {datetime.fromtimestamp(time.time() + wait_seconds).strftime('%H:%M:%S')}")

            time.sleep(wait_seconds)

    def run(self, monitor=False, interval=5):
        """
        Main execution flow

        Args:
            monitor: If True, continuously check for appointments
            interval: Minutes between checks when monitoring (default: 5)
        """
        try:
            self.setup_driver()

            # Navigate and login
            self.navigate_to_login()

            if not self.login():
                print("Login failed")
                return False

            # Handle OTP
            if not self.handle_otp():
                print("OTP verification failed")
                return False

            print("✅ Login successful!")

            # Show all open tabs for debugging
            print(f"Open tabs: {len(self.driver.window_handles)}")
            print(f"Current URL: {self.driver.current_url}")

            # Select London location
            if not self.select_london_location():
                print("Warning: Could not select London automatically")

            # Check for appointments (once or continuously)
            if monitor:
                self.monitor_appointments(interval_minutes=interval)
            else:
                found = self.check_appointments()
                if not found:
                    print("\n" + "="*60)
                    print("No appointments available at this time")
                    print("="*60)
                    print("\nTip: Run with --monitor flag to continuously check")

            # Keep browser open
            print("\n" + "="*60)
            print("Browser will remain open")
            print("Press Ctrl+C when done")
            print("="*60)

            while True:
                time.sleep(10)

        except KeyboardInterrupt:
            print("\nShutting down...")
        except Exception as e:
            print(f"Error during execution: {e}")
            import traceback
            traceback.print_exc()
        finally:
            if self.driver:
                self.human_delay(2, 3)
                # Uncomment to auto-close browser
                # self.driver.quit()


def main():
    import argparse

    parser = argparse.ArgumentParser(description='VFS Global Visa Appointment Checker')
    parser.add_argument('--monitor', action='store_true',
                       help='Continuously monitor for appointments')
    parser.add_argument('--interval', type=int, default=5,
                       help='Minutes between checks when monitoring (default: 5)')
    args = parser.parse_args()

    print("="*60)
    print("VFS Global Visa Appointment Checker")
    print("="*60)

    # Get credentials from environment variables or user input
    email = os.getenv('VFS_EMAIL')
    password = os.getenv('VFS_PASSWORD')

    if not email:
        email = input("Enter your VFS email: ")
    if not password:
        import getpass
        password = getpass.getpass("Enter your VFS password: ")

    mode = "Continuous monitoring" if args.monitor else "Single check"
    print(f"\nMode: {mode}")
    if args.monitor:
        print(f"Check interval: {args.interval} minute(s)")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    checker = VFSAppointmentChecker(email, password)
    checker.run(monitor=args.monitor, interval=args.interval)


if __name__ == "__main__":
    main()
