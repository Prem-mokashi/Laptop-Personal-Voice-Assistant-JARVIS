"""
JARVIS Configuration Template
==============================
Copy this file to 'config.py' and fill in your personal settings.
DO NOT commit config.py to version control!
"""

# ============================================================================
# LANGUAGE & VOICE SETTINGS
# ============================================================================

# Speech Recognition Language (what JARVIS listens to)
# Options: 'en-us' (US English), 'en-gb' (UK English), 'en-in' (Indian English)
#          'hi-in' (Hindi), 'es-es' (Spanish), 'fr-fr' (French), etc.
SPEECH_RECOGNITION_LANGUAGE = "en-in"  # Current: English (India)

# Text-to-Speech Voice (how JARVIS speaks)
# 0 = Male voice (David), 1 = Female voice (Zira)
# Run the voice listing script to see all available voices on your system
TTS_VOICE_INDEX = 1  # 1 for female (Current), 0 for male

# Speech Rate (words per minute)
# Default: 200, Slower: 150, Faster: 250
TTS_SPEECH_RATE = 150

# Speech Volume (0.0 to 1.0)
TTS_VOLUME = 0.9


# ============================================================================
# API KEYS
# ============================================================================

# NewsAPI - Get your free API key from: https://newsapi.org/
NEWS_API_KEY = "YOUR_NEWS_API_KEY"

# OpenCage Geocoding API - Get your free API key from: https://opencagedata.com/
OPENCAGE_API_KEY = "_OPEN_CAGE_GEOCODE_API_KEY_"


# ============================================================================
# EMAIL CONFIGURATION
# ============================================================================

# Gmail credentials for sending emails
# Note: You may need to enable "Less secure app access" or use App Passwords
EMAIL_ADDRESS = "YOUR_MAIL_ID@gmail.com"
EMAIL_PASSWORD = "YOUR_PASSWORD"


# ============================================================================
# FILE PATHS
# ============================================================================

# Directory where your music files are stored
MUSIC_DIRECTORY = "E:\\music"

# Directory for saving recordings
RECORDING_BASE_PATH = "E:\\amFOSS\\JARVIS\\Recorded"
SCREEN_RECORDING_PATH = f"{RECORDING_BASE_PATH}\\Screen"
AUDIO_RECORDING_PATH = f"{RECORDING_BASE_PATH}\\Audio"
FINAL_RECORDING_PATH = f"{RECORDING_BASE_PATH}\\SCREENRECORDED"


# ============================================================================
# MOBILE CAMERA CONFIGURATION
# ============================================================================

# IP Webcam app URL (Install "IP Webcam" app on your Android phone)
# Replace with your phone's IP address shown in the app
MOBILE_CAMERA_URL = "http://_IP_Webcam_IP_address_/shot.jpg"


# ============================================================================
# APPLICATION PATHS (Windows)
# ============================================================================

# System applications (usually don't need to change these)
CALCULATOR_PATH = "C:\\Windows\\System32\\calc.exe"
NOTEPAD_PATH = "c:\\Windows\\System32\\notepad.exe"
PAINT_PATH = "c:\\Windows\\System32\\mspaint.exe"

# Third-party applications (update these based on your installation)
DISCORD_PATH = "..\\..\\Discord.exe"
VSCODE_PATH = "..\\..\\Code.exe"
SPOTIFY_PATH = "..\\..\\Spotify.exe"
LTSPICE_PATH = "..\\..\\XVIIx64.exe"
STEAM_PATH = "..\\..\\steam.exe"
VLC_PATH = "C:\\Program Files\\VideoLAN\\VLC\\vlc.exe"
EDGE_PATH = "..\\..\\MicrosoftEdge.exe"


# ============================================================================
# PERSONAL INFORMATION
# ============================================================================

# Your personal details (used in responses)
USER_NAME = "Sujith"
UNIVERSITY_NAME = "Amrita Vishwa Vidyapeetam"
DEGREE = "Bachelor in Computer Science and Artificial Intelligence"


# ============================================================================
# SOCIAL MEDIA & ACCOUNTS
# ============================================================================

# Your social media profile URLs
TWITTER_URL = "https://twitter.com/Suj8_116"
GITHUB_URL = "https://github.com/BolisettySujith"
GITLAB_URL = "https://gitlab.com/-/profile"


# ============================================================================
# SCHEDULE CONFIGURATION
# ============================================================================

# Your weekly schedule (customize as needed)
WEEKLY_SCHEDULE = {
    "monday": "Boss from 9:00 to 9:50 you have Cultural class, from 10:00 to 11:50 you have mechanics class, from 12:00 to 2:00 you have brake, and today you have sensors lab from 2:00",
    "tuesday": "Boss from 9:00 to 9:50 you have English class, from 10:00 to 10:50 you have break,from 11:00 to 12:50 you have ELectrical class, from 1:00 to 2:00 you have brake, and today you have biology lab from 2:00",
    "wednesday": "Boss today you have a full day of classes from 9:00 to 10:50 you have Data structures class, from 11:00 to 11:50 you have mechanics class, from 12:00 to 12:50 you have cultural class, from 1:00 to 2:00 you have brake, and today you have Data structures lab from 2:00",
    "thursday": "Boss today you have a full day of classes from 9:00 to 10:50 you have Maths class, from 11:00 to 12:50 you have sensors class, from 1:00 to 2:00 you have brake, and today you have english lab from 2:00",
    "friday": "Boss today you have a full day of classes from 9:00 to 9:50 you have Biology class, from 10:00 to 10:50 you have data structures class, from 11:00 to 12:50 you have Elements of computing class, from 1:00 to 2:00 you have brake, and today you have Electronics lab from 2:00",
    "saturday": "Boss today you have a full day of classes from 9:00 to 11:50 you have maths lab, from 12:00 to 12:50 you have english class, from 1:00 to 2:00 you have brake, and today you have elements of computing lab from 2:00",
    "sunday": "Boss today is holiday but we can't say anything when they will bomb with any assignments"
}
