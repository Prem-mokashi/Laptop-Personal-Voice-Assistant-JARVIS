# JARVIS Setup Guide

This guide will help you set up and configure JARVIS on your Windows system.

## Prerequisites

- **Operating System**: Windows 10 or later
- **Python**: Version 3.6 or higher
- **Microphone**: For voice commands
- **Internet Connection**: For most features

## Step-by-Step Installation

### 1. Clone the Repository

```bash
git clone https://github.com/BolisettySujith/JARVIS.git
cd JARVIS
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Note**: If you encounter errors during installation, refer to [ERRORS.md](ERRORS/ERRORS.md) for troubleshooting.

### 3. Configure API Keys

You need to obtain API keys for certain features:

#### NewsAPI (for news feature)
1. Visit [https://newsapi.org/](https://newsapi.org/)
2. Sign up for a free account
3. Copy your API key
4. Update line 999 in `JARVIS.py` and `JarvisWithoutGUI.py`:
   ```python
   MAIN_URL_= "https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey=YOUR_API_KEY_HERE"
   ```

#### OpenCage Geocoding API (for phone number location tracking)
1. Visit [https://opencagedata.com/](https://opencagedata.com/)
2. Sign up for a free account
3. Copy your API key
4. Update line 13 in `PhoneNumer.py`:
   ```python
   API_key = "YOUR_OPENCAGE_API_KEY_HERE"
   ```

### 4. Configure Email (Optional)

To enable email sending feature:

1. Update lines 797-798 in `JARVIS.py` (and similar lines in `JarvisWithoutGUI.py`):
   ```python
   server.login("your_email@gmail.com", "your_password")
   server.sendmail("your_email@gmail.com", to, content)
   ```

2. **Important**: For Gmail, you may need to:
   - Enable "Less secure app access" in your Google Account settings, OR
   - Use an [App Password](https://support.google.com/accounts/answer/185833)

### 5. Configure File Paths

#### Music Directory
Update the music directory path (line 244 in `JARVIS.py`):
```python
music_dir = 'C:\\Users\\YourName\\Music'  # Change to your music folder
```

#### Recording Paths
Update recording paths in `Recordings.py` (lines 16-18):
```python
VideoFile_name = f'C:\\Users\\YourName\\Recordings\\Screen\\VideoFile-{time_stamp}.mp4'
AudioFile_name = f'C:\\Users\\YourName\\Recordings\\Audio\\AudioFile-{time_stamp}.wav'
OutputFileName = f'C:\\Users\\YourName\\Recordings\\Final\\VideoFile-{time_stamp}.mp4'
```

Make sure these directories exist before running screen recording.

### 6. Configure Application Paths (Optional)

If you want to open/close applications, update the paths in the `OpenApp()` and `CloseApp()` functions:

- Discord: Line 811
- VS Code: Line 815
- Spotify: Line 819
- Steam: Line 823
- VLC: Line 825

### 7. Mobile Camera Setup (Optional)

To use your phone as a webcam:

1. Install [IP Webcam](https://play.google.com/store/apps/details?id=com.pas.webcam) on your Android phone
2. Open the app and tap "Start Server"
3. Note the IP address shown at the bottom (e.g., `192.168.1.100:8080`)
4. Update line 389 in `JARVIS.py`:
   ```python
   URL = "http://192.168.1.100:8080/shot.jpg"
   ```

### 8. Customize Personal Information (Optional)

Update personal details in the `Fun()` function:
- Your name (line 632)
- University name (line 634)

### 9. Configure UI Paths (For GUI Version)

Update the paths to UI assets in `JARVIS.py` (lines 1050-1090) to match your installation directory.

## Running JARVIS

### GUI Version (Recommended)
```bash
python JARVIS.py
```

### Terminal Version
```bash
python JarvisWithoutGUI.py
```

## First Run

1. When you first run JARVIS, say **"wake up"** to activate it
2. JARVIS will greet you and wait for commands
3. Say **"Jarvis"** followed by your command (e.g., "Jarvis what time is it")
4. To exit, say **"goodbye"**

## Common Commands

- **"Jarvis what time is it"** - Get current time
- **"Jarvis play [song name] on YouTube"** - Play a song
- **"Jarvis open Google"** - Open Google in browser
- **"Jarvis take a screenshot"** - Capture screen
- **"Jarvis tell me a joke"** - Get a programming joke
- **"Jarvis what can you do"** - List capabilities
- **"Jarvis sleep"** - Put JARVIS to sleep (say "wake up" to reactivate)
- **"Jarvis goodbye"** - Exit the program

## Troubleshooting

### Microphone Not Working
- Check Windows microphone permissions
- Ensure PyAudio is properly installed
- Test your microphone in Windows settings

### Module Import Errors
- Reinstall requirements: `pip install -r requirements.txt --force-reinstall`
- Check Python version: `python --version` (should be 3.6+)

### Application Paths Not Working
- Verify the application is installed
- Update the path to match your installation location
- Use absolute paths instead of relative paths

### API Features Not Working
- Verify your API keys are correct
- Check your internet connection
- Ensure you haven't exceeded API rate limits

## Security Notes

⚠️ **Important Security Considerations**:

1. **Never commit your API keys** to version control
2. **Use App Passwords** for Gmail instead of your actual password
3. **Keep your config.py private** if you create one
4. Consider using environment variables for sensitive data

## Additional Resources

- [ERRORS.md](ERRORS/ERRORS.md) - Common errors and solutions
- [CONTRIBUTING.md](CONTRIBUTING.md) - How to contribute
- [README.md](README.md) - Full feature list

## Need Help?

If you encounter issues not covered here:
1. Check the [ERRORS.md](ERRORS/ERRORS.md) file
2. Search existing GitHub issues
3. Create a new issue with detailed information about your problem

---

**Enjoy using JARVIS!** 🤖
