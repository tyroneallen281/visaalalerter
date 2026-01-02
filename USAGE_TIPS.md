# Usage Tips & What to Expect

## What Happens When You Run the Script

### 1. Browser Opens
- Chrome browser window opens automatically
- **DO NOT CLOSE IT**

### 2. Main Page Loads
- Script navigates to VFS Global booking page
- Waits 5-8 seconds for page to load
- Accepts cookie banner if present

### 3. Login Tab Opens
- Script clicks "Sign In" button
- **NEW TAB OPENS** with login form
- Script automatically switches to login tab
- Waits for Angular app to load (3-5 seconds)

### 4. Login Process
- Script enters your email (character by character)
- Script enters your password (character by character)
- Script clicks login button

### 5. OTP Required ⚠️
```
============================================================
OTP VERIFICATION REQUIRED
============================================================
Please check your email for the OTP code
Enter the OTP in the browser window (login tab)
Waiting for OTP submission...
============================================================
```

**YOUR ACTION REQUIRED:**
1. Check your email inbox (and spam folder)
2. Get the OTP code
3. **Manually type it in the browser window** (the login tab)
4. Click submit/verify
5. You have **120 seconds** to do this

### 6. After OTP
- Script confirms login success
- Shows how many tabs are open
- Attempts to select London location
- Navigates to appointment booking page

### 7. Checking Appointments
- Script looks for available appointment dates
- If found: **Big alert** with dates
- If not found: Shows "No appointments available"

### 8. Monitor Mode (Optional)
If you used `--monitor` flag:
- Script keeps checking every X minutes
- Shows countdown to next check
- Stops when appointments are found

## Common Issues & Solutions

### "Login form elements not found"
- **Check**: Is the login tab open in the browser?
- **Fix**: The script should auto-switch, but if not, check the screenshot files

### "Timeout waiting for OTP"
- **Cause**: You took more than 120 seconds to enter OTP
- **Fix**: Restart script, be ready with email open

### "No cookie banner found"
- **Not a problem**: Cookies may have been accepted before
- Script continues normally

### Browser closes immediately
- **Cause**: Python error occurred
- **Fix**: Check console output for error messages
- Look for screenshot files: `debug_*.png`

## Screenshots Saved

The script automatically saves screenshots when issues occur:
- `debug_before_login.png` - Page before login attempt
- `debug_login_failed.png` - When email field not found
- `debug_timeout.png` - When timeout occurs

Share these screenshots if you need help debugging!

## Tips for Success

1. **Be Ready for OTP**: Have your email open in another window
2. **Don't Close Browser**: Let the script control it
3. **Monitor Mode**: Use `--interval 5` or higher to avoid rate limiting
4. **Best Times**: Early morning (6-8 AM) or late night often have new slots
5. **Multiple Windows**: The script opens 2 tabs - main page + login tab

## Example Output

```
============================================================
VFS Global Visa Appointment Checker
============================================================

Mode: Single check
Time: 2026-01-02 08:45:00

Setting up browser...
Browser setup complete
Navigating to VFS Global booking page...
Waiting for page to load...
Checking for cookie consent banner...
Accepted cookies
Looking for login button...
Found login link using: //a[contains(text(), 'Sign In')]
Clicked login link
Waiting for login tab to open...
Switched to login tab: https://visa.vfsglobal.com/account/login
Attempting to login...
Found email field using: id=mat-input-0
Entered email: your@email.com
Found password field using: id=mat-input-1
Entered password
Submitted login form

============================================================
OTP VERIFICATION REQUIRED
============================================================
[ENTER OTP HERE IN BROWSER]

✅ Login successful!
Open tabs: 2
Current URL: https://visa.vfsglobal.com/account/dashboard
Navigating to appointment booking page...
Checking for available appointments...

🎉 APPOINTMENTS AVAILABLE! 🎉
============================================================
```
