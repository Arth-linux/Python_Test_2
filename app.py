
from pathlib import Path

from flask import Flask, render_template, send_from_directory, abort

app = Flask(__name__)

# --------------------------------------------------
# PHOTO FOLDER CONFIGURATION
# --------------------------------------------------

PHOTO_FOLDER = Path(r"D:\Photos\Us")

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".webp"
}


# --------------------------------------------------
# LOVING MESSAGES FOR EACH PHOTO
# --------------------------------------------------


LOVE_MESSAGES = [
    "If I could choose again, I would still choose you. ❤️",

    "Your smile is my favourite view in the entire world. 🥹",

    "I don't need a perfect life; I just need you in mine. 💗",

    "Every moment with you becomes a memory I want to keep forever.",

    "You are not just someone I love; you are my favourite person. ❤️",

    "I wish I could pause every beautiful moment we spend together.",

    "Even on my worst days, thinking about you makes me smile. 🥰",

    "You have a special place in my heart that nobody could ever replace.",

    "I fall in love with you in the smallest moments, again and again.",

    "Your happiness means more to me than you will ever know. 💕",

    "I wish you could see yourself through my eyes. You are so special.",

    "Every picture of us reminds me how lucky I am to have you.",

    "You make ordinary days feel like the most beautiful memories.",

    "I want to be the reason you smile, not the reason you cry.",

    "Your hand in mine is my favourite feeling in the world. 🫶",

    "I never want you to question how much you mean to me.",

    "You are my favourite notification, favourite thought, and favourite person.",

    "No distance, argument, or difficult day can change how much I love you.",

    "I wish I could give you a hug through this screen right now. 🫂",

    "You are the sweetest chapter of my life.",

    "I don't just love your beautiful smile; I love the person behind it.",

    "I want to celebrate your happiest days and stand beside you on the hardest ones.",

    "You are my little world, and I never want to take you for granted.",

    "I could look at these pictures a thousand times and never get bored.",

    "Every adventure is better when you are beside me.",

    "You make my heart feel at home. ❤️",

    "I want a lifetime of random pictures, silly jokes, and unforgettable memories with you.",

    "If love had a favourite face, mine would always be yours.",

    "I may not always find the perfect words, but my feelings for you are real.",

    "I want to grow with you, learn with you, and make life beautiful together.",

    "Your laugh is a sound I could listen to forever.",

    "I don't need thousands of reasons to love you. Being you is enough.",

    "I hope we never stop being silly, romantic, and crazy about each other.",

    "You deserve all the love, care, patience, and happiness in this world.",

    "I want to make memories with you that we will talk about when we are old.",

    "Even a simple day with you becomes my favourite day.",

    "I am sorry for the moments when my actions didn't show how much I care.",

    "I never intended to hurt you, and I truly regret making you feel that way.",

    "Your feelings matter to me, even when I fail to understand them immediately.",

    "I don't want to win arguments; I want us to understand each other.",

    "I promise to listen more, understand better, and never take your feelings lightly.",

    "You deserve a love that makes you feel safe, respected, and appreciated.",

    "I know sorry is just a word unless I show it through my actions.",

    "I cannot change what happened today, but I can learn and do better tomorrow.",

    "Please never think that one bad moment changes how precious you are to me.",

    "I want us to solve problems together, not let them come between us.",

    "Your tears are never something I want to cause.",

    "I am not perfect, but I genuinely want to become better for us.",

    "I want to protect our happiness, not let my mistakes hurt it.",

    "Thank you for being part of my life and giving me so many beautiful memories.",

    "I am grateful for every laugh, every hug, every conversation, and every moment.",

    "If I had to relive my favourite memories, I would choose the ones with you.",

    "You are my favourite hello and the person I never want to say goodbye to.",

    "I want countless more birthdays, celebrations, trips, and quiet evenings with you.",

    "One day, I hope we look back at these pictures and smile at how far we have come.",

    "No matter how busy life gets, I never want us to stop choosing each other.",

    "I want to keep making you feel loved, not just today but every single day.",

    "You are my favourite person, my sweetest memory, and my biggest blessing.",

    "And if I could send one message to your heart, it would simply be: I LOVE YOU, MY JAAN. ❤️"
]


FINAL_MESSAGE = """
My Jaan ❤️

I am genuinely sorry for hurting you.
I never want to be the reason behind your tears or sadness.

You mean more to me than words can explain.
I know that saying sorry cannot instantly fix everything,
but I promise to learn from my mistakes and do better.

I don't want to lose the beautiful happiness we share.
I want more smiles, more hugs, more memories,
more silly moments, and a lifetime of love with you.

Please forgive me when you are ready.

I LOVE YOU SO MUCH, MY JAAN. ❤️

Forever yours. 💗
"""


# --------------------------------------------------
# GET PHOTOS FROM YOUR COMPUTER
# --------------------------------------------------

def get_photos():
    if not PHOTO_FOLDER.exists():
        return []

    photos = [
        file.name
        for file in PHOTO_FOLDER.iterdir()
        if file.is_file()
        and file.suffix.lower() in IMAGE_EXTENSIONS
    ]

    # Sort photos alphabetically: 01.jpg, 02.jpg, 03.jpg...
    photos.sort(key=lambda name: name.lower())

    return photos


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/")
def home():
    photos = get_photos()

    return render_template(
        "index.html",
        photos=photos,
        messages=LOVE_MESSAGES,
        final_message=FINAL_MESSAGE
    )


# --------------------------------------------------
# SERVE PHOTOS
# --------------------------------------------------

@app.route("/photo/<path:filename>")
def serve_photo(filename):
    photos = get_photos()

    if filename not in photos:
        abort(404)

    return send_from_directory(PHOTO_FOLDER, filename)


# --------------------------------------------------
# RUN APPLICATION
# --------------------------------------------------

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
