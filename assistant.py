from speak import speak
from listen import listen
from commands import run_command
import time

# ---------------- MAIN ASSISTANT LOOP ---------------- #
def start_assistant():
    """
    Starts the Gen-Z Voice Assistant loop
    Runs safely inside a thread (GUI compatible)
    """

    speak("Hello Boss! Gen Z Assistant ready hai 😎")
    speak("Tum bol sakte ho, main sun raha hoon")

    while True:
        try:
            command = listen()

            if command and len(command.strip()) > 0:
                run_command(command)

            time.sleep(0.3)

        except KeyboardInterrupt:
            speak("Assistant band ho raha hai, Allah Hafiz 👋")
            break

        except Exception as e:
            print("Error:", e)
            speak("Kuch masla aa gaya hai, dobara try karo 😅")


# ---------------- DIRECT RUN (OPTIONAL) ---------------- #
if __name__ == "__main__":
    start_assistant()
