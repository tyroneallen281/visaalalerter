# Setup Guide

## Setting Up Credentials (Recommended Method)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Create `.env` File

Create a file named `.env` in the project root directory (same folder as `vfs_appointment_booker.py`):

**Windows:**
```powershell
# Using PowerShell
notepad .env
```

**Linux/Mac:**
```bash
nano .env
# or
touch .env
```

### Step 3: Add Your Credentials

In the `.env` file, add:
```
VFS_EMAIL=your.email@example.com
VFS_PASSWORD=yourpassword
```

Replace with your actual VFS Global credentials.

### Step 4: Save and Verify

Save the file. Your `.env` should look like:
```
VFS_EMAIL=john.doe@gmail.com
VFS_PASSWORD=MySecurePass123
```

**Important**:
- The `.env` file is automatically ignored by git (in `.gitignore`)
- Never commit this file or share it
- No quotes needed around values

### Step 5: Run the Script

```bash
python vfs_appointment_booker.py
```

The script will automatically load credentials from `.env` - no need to type them each time!

---

## Alternative Methods

### Method 2: System Environment Variables (Permanent)

**Windows:**
1. Press `Win + R`, type `sysdm.cpl`, press Enter
2. Go to "Advanced" tab → "Environment Variables"
3. Under "User variables", click "New"
4. Add:
   - Variable name: `VFS_EMAIL`
   - Variable value: `your.email@example.com`
5. Repeat for `VFS_PASSWORD`
6. Click OK and restart your terminal

**Linux/Mac:**
Add to `~/.bashrc` or `~/.zshrc`:
```bash
export VFS_EMAIL="your.email@example.com"
export VFS_PASSWORD="yourpassword"
```
Then run: `source ~/.bashrc`

### Method 3: Session-Based (Temporary)

**Windows PowerShell:**
```powershell
$env:VFS_EMAIL="your.email@example.com"
$env:VFS_PASSWORD="yourpassword"
python vfs_appointment_booker.py
```

**Windows CMD:**
```cmd
set VFS_EMAIL=your.email@example.com
set VFS_PASSWORD=yourpassword
python vfs_appointment_booker.py
```

**Linux/Mac:**
```bash
export VFS_EMAIL="your.email@example.com"
export VFS_PASSWORD="yourpassword"
python vfs_appointment_booker.py
```

*Note: Variables disappear when you close the terminal*

### Method 4: Interactive Input

Simply run without setting variables:
```bash
python vfs_appointment_booker.py
```
The script will prompt you to enter credentials each time.

---

## Why `.env` File is Best

✅ **Secure** - File is gitignored, won't be committed
✅ **Convenient** - Set once, use forever
✅ **Easy to update** - Just edit the file
✅ **Standard practice** - Used by most Python projects
✅ **No system changes** - Doesn't require admin rights
