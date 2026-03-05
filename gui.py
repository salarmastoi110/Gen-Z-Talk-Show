import tkinter as tk
from PIL import Image, ImageTk
import threading
from assistant import start_assistant

# ---------------- GUI WINDOW ---------------- #
def launch_gui():
    window = tk.Tk()
    window.title("Gen-Z Desktop Voice Assistant")
    window.geometry("420x550")
    window.resizable(False, False)
    window.configure(bg="#000000")

    # ---------------- IMAGE ---------------- #
    try:
        img = Image.open("assets/genz.png")
        img = img.resize((300, 300))
        photo = ImageTk.PhotoImage(img)

        img_label = tk.Label(window, image=photo, bg="black")
        img_label.image = photo
        img_label.pack(pady=20)
    except:
        img_label = tk.Label(
            window,
            text="🤖 Gen-Z Assistant",
            fg="white",
            bg="black",
            font=("Arial", 22, "bold")
        )
        img_label.pack(pady=40)

    # ---------------- TEXT ---------------- #
    title = tk.Label(
        window,
        text="Gen-Z Voice Assistant",
        fg="gold",
        bg="black",
        font=("Arial", 18, "bold")
    )
    title.pack(pady=5)

    subtitle = tk.Label(
        window,
        text="Created by Salar Mastoi",
        fg="white",
        bg="black",
        font=("Arial", 12)
    )
    subtitle.pack(pady=5)

    status_label = tk.Label(
        window,
        text="Status: Idle 😴",
        fg="lightgreen",
        bg="black",
        font=("Arial", 12)
    )
    status_label.pack(pady=15)

    # ---------------- START ASSISTANT ---------------- #
    def start_thread():
        status_label.config(text="Status: Listening 🎤")
        thread = threading.Thread(target=start_assistant)
        thread.daemon = True
        thread.start()

    start_btn = tk.Button(
        window,
        text="🎤 Start Listening",
        command=start_thread,
        bg="gold",
        fg="black",
        font=("Arial", 14, "bold"),
        width=18,
        height=2,
        relief="raised"
    )
    start_btn.pack(pady=25)

    # ---------------- EXIT BUTTON ---------------- #
    exit_btn = tk.Button(
        window,
        text="❌ Exit",
        command=window.destroy,
        bg="red",
        fg="white",
        font=("Arial", 12),
        width=12
    )
    exit_btn.pack(pady=10)

    window.mainloop()


# ---------------- RUN GUI ---------------- #
if __name__ == "__main__":
    launch_gui()