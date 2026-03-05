import random

# ---------------- GEN-Z RANDOM TALKS ---------------- #
def random_talk():
    """
    Returns a random Gen-Z style motivational or funny line.
    """

    talks = [
        "Zindagi tough hai, lekin tum tougher ho 💪",
        "Break lo, phir comeback karo 🔥",
        "Coding + consistency = success 🚀",
        "Chill karo, thoda Netflix & coffee ☕😎",
        "Tumhari awaaz hi tumhari energy hai 😏",
        "Mistakes karna normal hai, bas seekhna zaruri hai 📚",
        "Boss level mindset = daily grind + fun 😎🎮",
        "Focus + Hustle = Gen-Z Power 💯",
        "Smile karo, dunia tumhare saath hai 😄",
        "Tum already legend ho, bas aware ho jao 👑"
    ]

    return random.choice(talks)
