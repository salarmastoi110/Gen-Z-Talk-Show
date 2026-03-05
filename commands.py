import os
import webbrowser
from datetime import datetime

from speak import speak
from mood import detect_mood
from screen_analysis import analyze_screen
from random_talk import random_talk


# ---------------- MAIN COMMAND HANDLER ---------------- #
def run_command(command):
    """
    Handles all voice commands of Gen-Z Assistant
    """

    # -------- TIME & DATE -------- #
    if "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        speak(f"Abhi time hai {current_time}")

    elif "date" in command:
        current_date = datetime.now().strftime("%d %B %Y")
        speak(f"Aaj ki date hai {current_date}")

    # -------- WEB COMMANDS -------- #
    elif "youtube" in command:
        speak("YouTube khol raha hoon boss 😎")
        webbrowser.open("https://www.youtube.com")

    elif "google" in command:
        speak("Google open kar raha hoon")
        webbrowser.open("https://www.google.com")

    elif "github" in command:
        speak("GitHub khol raha hoon, coding mode on 💻")
        webbrowser.open("https://github.com")

    # -------- SYSTEM APPS -------- #
    elif "open vs code" in command or "open visual studio" in command:
        speak("VS Code open kar raha hoon")
        try:
            os.startfile("code")
        except:
            speak("VS Code ka path nahi mila")

    elif "open notepad" in command:
        speak("Notepad khol raha hoon")
        os.system("notepad")

    elif "open calculator" in command:
        speak("Calculator open ho raha hai")
        os.system("calc")

    # -------- SMART FEATURES -------- #
    elif "analyze my mood" in command or "check my mood" in command:
        speak("Tumhari awaaz analyze kar raha hoon")
        result = detect_mood(command)
        speak(result)

    elif "what am i doing" in command or "analyze screen" in command:
        result = analyze_screen()
        speak(result)

    elif "check my emotion" in command or "open camera" in command:
        speak("Camera on kar raha hoon, thora smile karo 😄")
        os.system("python face_emotion/detect_emotion.py")

    # -------- GEN-Z TALKS -------- #
    elif "motivate me" in command:
        speak(random_talk())

    elif "tell me something" in command:
        speak(random_talk())

    # -------- EXIT -------- #
    elif "exit" in command or "quit" in command or "band ho jao" in command:
        speak("Allah Hafiz Gen-Z Legend 👑")
        os._exit(0)

    # -------- UNKNOWN -------- #
    else:
        speak("Samajh nahi aaya, thora clear bolo 😅")