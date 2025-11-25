# INSTALLATION INSTRUCTIONS

## ⚠️ Important: Python is Not Installed

This application requires Python to run. Please follow these steps:

## Step 1: Install Python

1. Go to: https://www.python.org/downloads/
2. Download **Python 3.11** or **Python 3.12** (recommended)
3. **IMPORTANT**: During installation, check the box "Add Python to PATH"
4. Click "Install Now"
5. Wait for installation to complete
6. Restart PowerShell/Command Prompt

## Step 2: Verify Python Installation

Open PowerShell and run:
```powershell
python --version
```

You should see something like: `Python 3.11.x` or `Python 3.12.x`

If you see an error, Python is not in your PATH. Reinstall and check "Add to PATH".

## Step 3: Install FFmpeg

FFmpeg is required for video processing.

### Option A: Using Chocolatey (Recommended)
```powershell
# Install Chocolatey first (if not installed)
Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

# Then install FFmpeg
choco install ffmpeg
```

### Option B: Manual Installation
1. Download FFmpeg from: https://www.gyan.dev/ffmpeg/builds/
2. Download "ffmpeg-release-essentials.zip"
3. Extract to `C:\ffmpeg`
4. Add `C:\ffmpeg\bin` to Windows PATH:
   - Search "Environment Variables" in Windows
   - Click "Environment Variables"
   - Under "System Variables", find "Path"
   - Click "Edit" → "New"
   - Add: `C:\ffmpeg\bin`
   - Click OK on all windows
5. Restart PowerShell

### Verify FFmpeg:
```powershell
ffmpeg -version
```

## Step 4: Install Python Packages

Open PowerShell in the project folder and run:
```powershell
cd 'd:\New folder (2)'
pip install -r requirements.txt
```

This will install:
- streamlit (web interface)
- moviepy (video processing)
- SpeechRecognition (transcription)
- pydub (audio processing)
- Pillow (image support)

## Step 5: Run the Application

```powershell
cd 'd:\New folder (2)'
streamlit run app.py
```

The application will open in your browser at: http://localhost:8501

## Troubleshooting

### "pip is not recognized"
- Reinstall Python and check "Add to PATH"
- OR use: `python -m pip install -r requirements.txt`

### "FFmpeg not found"
- Make sure FFmpeg is installed and in PATH
- Restart PowerShell after adding to PATH

### "Module not found" errors
- Run: `pip install -r requirements.txt` again
- Make sure installation completed without errors

### Port already in use
- Close any other Streamlit applications
- OR run: `streamlit run app.py --server.port 8502`

## System Requirements

- **OS**: Windows 10 or higher
- **Python**: 3.8 or higher (3.11+ recommended)
- **RAM**: 4GB minimum (8GB recommended)
- **Disk Space**: 500MB for Python packages
- **Internet**: Required for speech transcription

## Quick Check Commands

```powershell
# Check Python
python --version

# Check pip
pip --version

# Check FFmpeg
ffmpeg -version

# Check installed packages
pip list
```

## Need Help?

1. Make sure Python is installed first
2. Make sure FFmpeg is installed
3. Make sure both are in your PATH
4. Restart PowerShell after installation
5. Run commands from the project folder: `d:\New folder (2)`

---

Once Python is installed, come back to this file and follow Steps 3-5!
