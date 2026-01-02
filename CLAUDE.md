# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

VFS Global Visa Appointment Checker - A Python automation script that monitors visa appointment availability on the VFS Global website for Portugal visa applications in London, UK.

**Purpose**: Help users monitor appointment slots without manual checking, as appointments are often fully booked and require constant monitoring.

## Technology Stack

- **Language**: Python 3.8+
- **Automation**: Selenium WebDriver with undetected-chromedriver
- **Anti-Detection**: Multiple stealth techniques to appear as human user

## Commands

### Setup
```bash
pip install -r requirements.txt
```

### Run Single Check
```bash
python vfs_appointment_booker.py
```

### Run Continuous Monitoring
```bash
# Check every 5 minutes (default)
python vfs_appointment_booker.py --monitor

# Custom interval
python vfs_appointment_booker.py --monitor --interval 10
```

### Set Credentials
```bash
# Windows PowerShell
$env:VFS_EMAIL="your.email@example.com"
$env:VFS_PASSWORD="yourpassword"

# Windows CMD
set VFS_EMAIL=your.email@example.com
set VFS_PASSWORD=yourpassword
```

## Architecture

### Main Components

1. **VFSAppointmentChecker Class** (`vfs_appointment_booker.py`)
   - Handles browser automation with stealth features
   - Manages login flow with OTP verification
   - Monitors appointment availability

2. **Human Simulation**
   - `human_delay()`: Random delays between actions
   - `human_type()`: Character-by-character typing with realistic pauses
   - `random_mouse_movement()`: Simulates natural mouse movements

3. **Core Flow**
   - Browser setup with anti-detection measures
   - Navigate to VFS Global booking page
   - Accept cookie consent if present
   - Click "Sign In" button (opens new tab)
   - **Tab switching**: Detect and switch to login tab
   - Login with email/password in new tab
   - Handle OTP verification (manual user input)
   - Navigate to appointment booking page
   - Select London location
   - Check for available appointments
   - Alert user when appointments found

### Key Design Decisions

- **Checking Only**: Script alerts users of availability but does not auto-book (user must manually book)
- **Stealth First**: Uses undetected-chromedriver and multiple anti-bot techniques
- **OTP Handling**: Manual entry required (120-second timeout) - no email automation
- **Browser Persistence**: Browser stays open for user verification and manual booking
- **Multi-Tab Aware**: Login form opens in new tab; script automatically detects and switches
- **Multiple Fallback Selectors**: Each element has 5-7 backup selectors for robustness

### Important Files

- `vfs_appointment_booker.py`: Main script with VFSAppointmentChecker class
- `requirements.txt`: Python dependencies (selenium, undetected-chromedriver)
- `.env.example`: Template for credentials (not committed to git)

## Notes for Development

- XPath selectors may break if VFS Global updates their UI - monitor for changes
- The script uses multiple fallback selectors for robustness
- Rate limiting is critical - recommend 5+ minute intervals for monitoring
- OTP timeout is set to 120 seconds - adjust if needed in `handle_otp()`
- **Login opens in NEW TAB** - `navigate_to_login()` handles tab detection and switching
- Debug screenshots saved automatically: `debug_before_login.png`, `debug_login_failed.png`, `debug_timeout.png`
- Both main page (Nuxt.js) and login page (Angular) are dynamic SPAs - require extended load waits
