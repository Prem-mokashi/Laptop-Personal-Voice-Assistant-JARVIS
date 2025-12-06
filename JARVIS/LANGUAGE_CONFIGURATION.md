# JARVIS Language Configuration

## Current Language Settings

### 🎤 Speech Recognition (Listening)
**Language**: English (India) - `en-in`
- **Technology**: Google Speech Recognition API
- **Library**: SpeechRecognition (speech_recognition)
- **Configuration**: Line 69 in `JARVIS.py` and `JarvisWithoutGUI.py`

```python
command1 = listener.recognize_google(voice, language='en-in')
```

### 🔊 Text-to-Speech (Speaking)
**Voice Engine**: Microsoft SAPI5 (Speech API)
- **Technology**: pyttsx3 with Windows SAPI5
- **Library**: pyttsx3
- **Current Voice**: Zira (Female) - `voices[1]` ✓
- **Alternative Voice**: David (Male) - `voices[0]`
- **Configuration**: Lines 48-49 in `JARVIS.py` and `JarvisWithoutGUI.py`

```python
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice (Current)
```

## Supported Languages

### Speech Recognition Languages
Google Speech Recognition supports many languages. You can change the language by modifying the `language` parameter:

| Language | Code | Example |
|----------|------|---------|
| English (US) | `en-us` | American English |
| English (UK) | `en-gb` | British English |
| English (India) | `en-in` | Indian English (Current) |
| Hindi | `hi-in` | हिन्दी |
| Spanish | `es-es` | Español |
| French | `fr-fr` | Français |
| German | `de-de` | Deutsch |
| Chinese | `zh-cn` | 中文 |
| Japanese | `ja-jp` | 日本語 |
| Korean | `ko-kr` | 한국어 |
| Arabic | `ar-sa` | العربية |
| Portuguese | `pt-br` | Português |
| Russian | `ru-ru` | Русский |
| Italian | `it-it` | Italiano |

For a complete list, see: [Google Speech Recognition Language Codes](https://cloud.google.com/speech-to-text/docs/languages)

## How to Change Language

### Method 1: Change Speech Recognition Language

1. Open `JARVIS.py` (line 69) or `JarvisWithoutGUI.py` (line 55)
2. Find this line:
   ```python
   command1 = listener.recognize_google(voice, language='en-in')
   ```
3. Replace `'en-in'` with your desired language code:
   ```python
   command1 = listener.recognize_google(voice, language='hi-in')  # For Hindi
   ```

### Method 2: Change Text-to-Speech Voice

#### Option A: Switch to Male Voice (David)
1. Open `JARVIS.py` (line 49) or `JarvisWithoutGUI.py` (line 38)
2. Change from `voices[1]` to `voices[0]`:
   ```python
   engine.setProperty('voice', voices[0].id)  # Male voice
   ```

#### Option B: List All Available Voices
Add this code to see all installed voices on your system:
```python
import pyttsx3
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
for index, voice in enumerate(voices):
    print(f"Voice {index}:")
    print(f" - ID: {voice.id}")
    print(f" - Name: {voice.name}")
    print(f" - Languages: {voice.languages}")
    print(f" - Gender: {voice.gender}")
    print()
```

#### Option C: Install Additional Voices
To get more language voices:
1. Go to Windows Settings → Time & Language → Speech
2. Click "Add voices"
3. Download additional language packs
4. Restart JARVIS and select the new voice by index

### Method 3: Adjust Speech Properties

You can also modify speech rate and volume:

```python
# Speech rate (words per minute)
engine.setProperty('rate', 150)  # Default is ~200

# Volume (0.0 to 1.0)
engine.setProperty('volume', 0.9)  # Default is 1.0
```

Add these lines after line 49 in `JARVIS.py`:
```python
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 150)     # Slower speech
engine.setProperty('volume', 0.9)   # Slightly quieter
```

## Multi-Language Support (Advanced)

### Creating a Bilingual JARVIS

To support multiple languages, you can create a configuration system:

```python
# Add to config.template.py
SPEECH_RECOGNITION_LANGUAGE = 'en-in'  # Language for listening
TTS_VOICE_INDEX = 0  # 0 for male, 1 for female
TTS_RATE = 150  # Speech speed
TTS_VOLUME = 0.9  # Volume level
```

Then modify the code to use these settings:

```python
# In JARVIS.py
from config import SPEECH_RECOGNITION_LANGUAGE, TTS_VOICE_INDEX, TTS_RATE, TTS_VOLUME

engine.setProperty('voice', voices[TTS_VOICE_INDEX].id)
engine.setProperty('rate', TTS_RATE)
engine.setProperty('volume', TTS_VOLUME)

# In take_Command function
command1 = listener.recognize_google(voice, language=SPEECH_RECOGNITION_LANGUAGE)
```

## Language-Specific Considerations

### English (India) - Current Setting
- **Accent**: Indian English pronunciation
- **Best for**: Users in India or familiar with Indian accent
- **Recognition**: Optimized for Indian English speech patterns

### English (US)
- **Accent**: American English pronunciation
- **Best for**: Users in North America
- **Code**: Change to `'en-us'`

### English (UK)
- **Accent**: British English pronunciation
- **Best for**: Users in UK/Europe
- **Code**: Change to `'en-gb'`

### Hindi Support
To use Hindi:
1. Change language to `'hi-in'`
2. Install Hindi language pack in Windows
3. Commands must be spoken in Hindi
4. Note: Code commands and function names remain in English

## Troubleshooting

### Voice Not Recognized
- **Issue**: JARVIS doesn't understand your accent
- **Solution**: Try different English variants (en-us, en-gb, en-in)

### No Voice Output
- **Issue**: JARVIS doesn't speak
- **Solution**: 
  - Check Windows speech settings
  - Verify SAPI5 voices are installed
  - Try different voice index (0, 1, 2, etc.)

### Wrong Language Detected
- **Issue**: Commands recognized in wrong language
- **Solution**: 
  - Speak clearly and slowly
  - Reduce background noise
  - Adjust microphone sensitivity

### Slow Response
- **Issue**: Recognition takes too long
- **Solution**: 
  - Check internet connection (Google API requires internet)
  - Reduce `phrase_time_limit` in code
  - Use offline recognition (requires additional setup)

## Offline Speech Recognition (Advanced)

For offline support, you can use:
- **CMU Sphinx** (pocketsphinx)
- **Vosk**
- **Whisper** (OpenAI)

Example with pocketsphinx:
```python
# Install: pip install pocketsphinx
try:
    command1 = listener.recognize_sphinx(voice)
except sr.UnknownValueError:
    command1 = 'None'
```

Note: Offline recognition is less accurate than Google's API.

## Best Practices

1. **Speak Clearly**: Enunciate words clearly for better recognition
2. **Reduce Noise**: Use in quiet environment
3. **Good Microphone**: Quality microphone improves accuracy
4. **Consistent Accent**: Stick to one language variant
5. **Internet Connection**: Required for Google Speech Recognition

## Summary

**Current Configuration:**
- 🎤 **Listening**: English (India) via Google Speech Recognition
- 🔊 **Speaking**: English (Female - Zira) via Windows SAPI5 ✓
- 🌐 **Internet**: Required for speech recognition
- 💻 **Platform**: Windows-specific (SAPI5)

**To Change:**
- Modify `language='en-in'` for different listening language
- Modify `voices[1]` to `voices[0]` for male voice
- Add rate/volume settings for speech customization

---

For more help, see [SETUP_GUIDE.md](SETUP_GUIDE.md)
