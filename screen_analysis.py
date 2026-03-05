import pygetwindow as gw

# ---------------- ACTIVE SCREEN ANALYSIS ---------------- #
def analyze_screen():
    """
    Detects the currently active window/app on Windows
    Returns a friendly Gen-Z style message
    """

    try:
        window = gw.getActiveWindow()
        if window is None or window.title.strip() == "":
            return "Kuch open nahi lag raha, chill karo 😎"
        else:
            return f"Abhi tum '{window.title}' use kar rahe ho 👀"
    except:
        return "Screen activity samajh nahi aayi 😅"
