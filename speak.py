import pyttsx3

# ---------------- INITIALIZE ENGINE ---------------- #
engine = pyttsx3.init()

# Voice speed (Gen-Z friendly)
engine.setProperty('rate', 165)

# Volume (0.0 to 1.0)
engine.setProperty('volume', 1.0)

# Try to select a clear voice (Windows safe)
voices = engine.getProperty('voices')
for voice in voices:
    if "english" in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break


# ---------------- SPEAK FUNCTION ---------------- #
def speak(text):
    """
    Converts text to speech.
    Safe for GUI + threading + EXE.
    """
    try:
        engine.say(text)
        engine.runAndWait()
    except RuntimeError:
        pass   # prevents crash if engine is busy