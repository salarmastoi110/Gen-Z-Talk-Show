import speech_recognition as sr

# ---------------- LISTEN FUNCTION ---------------- #
def listen():
    """
    Listens from microphone and converts speech to text.
    Returns lowercase string.
    Safe for GUI + EXE.
    """

    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 0.8
    recognizer.energy_threshold = 300

    with sr.Microphone() as source:
        try:
            print("🎤 Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
        except:
            return ""

    try:
        command = recognizer.recognize_google(audio, language="en-PK")
        print("👂 You said:", command)
        return command.lower()

    except sr.UnknownValueError:
        return ""

    except sr.RequestError:
        return ""