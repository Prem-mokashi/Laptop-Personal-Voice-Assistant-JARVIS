# Quick Answer: Language Used in JARVIS

## 🎤 Listening (Speech Recognition)
**Language**: **English (India)** - `en-in`
- Uses Google Speech Recognition API
- Requires internet connection
- Configured in line 69 of JARVIS.py

## 🔊 Speaking (Text-to-Speech)
**Voice**: **English (Female - Zira)** ✓
- Uses Microsoft SAPI5 (Windows Speech API)
- Voice index: 1 (Zira - Female) - Current
- Alternative: index 0 (David - Male)
- Configured in line 49 of JARVIS.py

## Quick Change Guide

### To Change Listening Language:
```python
# Line 69 in JARVIS.py
command1 = listener.recognize_google(voice, language='en-us')  # Change to US English
```

### To Change Speaking Voice:
```python
# Line 49 in JARVIS.py
engine.setProperty('voice', voices[0].id)  # Change to male voice
```

### Supported Languages:
- `en-us` - English (US)
- `en-gb` - English (UK)  
- `en-in` - English (India) ✓ Current
- `hi-in` - Hindi
- `es-es` - Spanish
- `fr-fr` - French
- And many more...

For detailed instructions, see [LANGUAGE_CONFIGURATION.md](LANGUAGE_CONFIGURATION.md)
