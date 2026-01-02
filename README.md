# VFS Global Visa Appointment Checker

Automated Python script to monitor and check for available visa appointments on VFS Global for Portugal visa applications from the UK (London location).

## Features

- **Stealth Automation**: Uses undetected-chromedriver to bypass bot detection
- **Human-like Behavior**: Random delays, realistic typing speed, mouse movements
- **OTP Support**: Pauses for manual OTP entry from email
- **London Location**: Automatically selects London appointment center
- **Appointment Detection**: Alerts when appointment slots become available
- **Continuous Monitoring**: Optional mode to repeatedly check for appointments
- **Visual Alerts**: Clear notifications when appointments are found

## Prerequisites

- Python 3.8 or higher
- Google Chrome browser installed
- VFS Global account with valid credentials

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd visaalalerter
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:
```bash
# Copy the example file
copy .env.example .env   # Windows
cp .env.example .env     # Linux/Mac
```

4. Edit `.env` and add your VFS credentials:
```
VFS_EMAIL=your.email@example.com
VFS_PASSWORD=yourpassword
```

See [setup_guide.md](setup_guide.md) for detailed instructions and alternative methods.

## Usage

### Single Check Mode (Default)

Checks once for available appointments:

```bash
# Using environment variables
python vfs_appointment_booker.py

# Or enter credentials when prompted
python vfs_appointment_booker.py
```

### Continuous Monitoring Mode

Repeatedly checks for appointments at regular intervals:

```bash
# Check every 5 minutes (default)
python vfs_appointment_booker.py --monitor

# Check every 10 minutes
python vfs_appointment_booker.py --monitor --interval 10

# Check every 2 minutes
python vfs_appointment_booker.py --monitor --interval 2
```

### Setting Credentials

**Recommended**: Use a `.env` file (see Installation step 3-4 above)

**Alternative**: Enter credentials when prompted each time you run the script

For more credential setup options, see [setup_guide.md](setup_guide.md)

### What Happens During Execution

1. Browser opens and navigates to VFS Global booking page
2. Script accepts cookies and clicks "Sign In"
3. **NEW LOGIN TAB OPENS** - script automatically switches to it
4. Script enters your email and password in the login tab
5. **YOU MUST**: Check your email for OTP and enter it in the **login tab** browser window (you have 120 seconds)
6. After OTP verification, script navigates to appointment page
7. Script selects London as location
8. Script checks for available appointments
9. If appointments found, you'll see a clear alert with available dates
10. Browser remains open so you can manually book your preferred slot
11. In monitor mode, script continues checking until appointments are found

**📖 For detailed step-by-step guide, see [USAGE_TIPS.md](USAGE_TIPS.md)**

## Important Notes

- **OTP Handling**: When the script pauses for OTP, check your email and manually enter the code in the browser window
- **Browser Window**: Do NOT close the browser window during execution
- **Manual Booking**: This script only checks for appointments - you must manually book when available
- **Bot Detection**: The script uses stealth techniques, but VFS may still detect automation. Use responsibly
- **Rate Limiting**: In monitor mode, use reasonable intervals (5+ minutes recommended) to avoid being blocked
- **Check Interval**: Appointments often appear early morning or late night - adjust your monitoring accordingly

## Troubleshooting

**Error: "Login form elements not found"**
- The website structure may have changed
- Check if the website is accessible
- Inspect element IDs in browser developer tools and update script

**Error: "Timeout waiting for OTP"**
- Make sure you enter the OTP within 120 seconds
- Check your email spam folder for OTP

**Error: "No available appointments found"**
- Appointments may be fully booked
- Try running with `--monitor` flag to continuously check
- Early morning (6-8 AM) and late night often have new slots released

**Browser closes immediately**
- Check for Python errors in console
- Ensure Chrome browser is installed

## Disclaimer

This script is for personal use to assist in checking appointment availability. Use it responsibly and in accordance with VFS Global's terms of service. Excessive automated requests may result in your account being blocked. The script does not automatically book appointments - you must manually complete the booking process.

## License

MIT License - Use at your own risk
