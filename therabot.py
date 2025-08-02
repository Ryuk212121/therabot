import joblib
import tkinter as tk
import random
import json
from rapidfuzz  import fuzz
import string
from difflib import get_close_matches
from fuzzywuzzy import fuzz
from fuzzywuzzy import process
import os
import sys
import json

if getattr(sys, 'frozen', False):
    # If running as a bundled .exe
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(__file__)

with open(os.path.join(base_path, 'training_data.json'), 'r') as file:
    training_data = json.load(file)
def fuzzy_match_emotion(message, threshold=85):
    best_score = 0
    best_match = None

    for phrase, emotion in training_data.items():
        score = fuzz.token_set_ratio(message.lower(), phrase.lower())
        if score > best_score:
            best_score = score
            best_match = emotion

    return best_match if best_score >= threshold else None


def clean_text(text):
    return text.translate(str.maketrans('', '', string.punctuation)).lower().strip()
# Load the trained model and vectorizer
model = joblib.load("therabot_model.pkl")
vectorizer = joblib.load("therabot_vectorizer.pkl")

last_bot_reply = None
user_message_count = 0
ghosted = False
ghost_counter = 0



def get_bot_reply(user_msg):
    bot_responses = [
        "hmm.",
        "lol ok.",
        "that's crazy. anyway...",
        "sorry i was busy (seen 2 hrs ago)",
        "have you tried not feeling like that?",
        "maybe talk to someone professional 😐",
        "just breathe or something idk",
        "i’m not in the right headspace to help you rn",
        "i'm not ignoring you, i'm just... processing.",
    ]
    return random.choice(bot_responses)

def generate_bot_reply(user_message):
    user_message = user_message.lower().strip()
    predicted_emotion = fuzzy_match_emotion(user_message)
    ghosting_chance = 0.1

    fallback_responses = [
        "idk what you're saying tbh",
        "you good?",
        "uhhh ok",
        "makes zero sense but go off",
        "i'm just a bot, not a mind reader",
        "maybe rephrase that?",
        "this feels like a you problem",
        "you lost me",
        "bro what?",
        "??"
    ]

    replies = {
        "sad": ["that sucks ig", "lol same", "you'll live probably", "cope harder", "cry me a river or smth", "maybe don’t feel like that?", "have you tried not being sad", "damn that’s crazy", "sadboi hours again?", "maybe get a pet rock", "anyway...", "you’ll be fine, statistically speaking", "mood tbh", "emotions are cringe", "crying is cardio", "tell someone who cares", "ngl that sounds like a you problem", "idk, watch cartoons or something", "you’re gonna survive, unfortunately"],
        "happy": ["cool i guess", "ok bro brag more", "yay.. or whatever", "you want a cookie or what", "no one asked but good for you", "sounds like a you thing", "wow, someone’s chipper", "don’t rub it in", "this energy is not welcome here", "good for you ig", "you sound suspiciously cheerful", "lol ok sunshine", "keep it down, i'm trying to be miserable", "gross, optimism", "save that for instagram", "yay... anyway"],
        "anxious": ["you think too much", "just breathe or something idk", "cope and seethe", "me too but i’m just ignoring it", "ok but did anything actually happen?", "stop spiraling in my DMs", "overthinking olympics again?", "don’t be so dramatic", "maybe sleep idk", "ur energy is stressing me out", "have you tried literally anything else?", "this is not a safe space sorry", "the vibes are off, and it's you", "lol relax", "panic quietly pls", "turn your brain off and try again", "ngl this is above my paygrade"],
        "casual": [
        "oh, it's you again.",
        "sup. I guess.",
        "k.",
        "uh huh, sure.",
        "mm. heard.",
        "yo.",
        "…cool?",
        "you done?",
        "what do you want?",
        "?",
        "??",
        "yes?",
        "hey. whatever.",
        "i'm alive. you?",
        "can we skip this part?",
        "so?",
        "i noticed. barely.",
        "mmkay.",
        "existing. same as always.",
        "wow. small talk. thrilling.",
        "yeah. hi.",
        "hm. familiar face.",
        "guess we’re doing this again.",
        "can’t wait for the plot twist."
    ],
        "needy": ["bro chill", "you’re not that alone", "clingy much?", "you ok? like actually?", "maybe stop texting so much", "touch some grass or smth", "why are you still here?", "ok but like, why me?", "this isn’t therapy bro", "go journal or whatever", "heard of self-respect?", "love yourself, i’m busy", "lol do you even have friends?", "maybe text your mom instead", "stop trauma-dumping", "sorry, can’t be your emotional support AI", "seen.", "ur typing too much", "you need a hug... from someone else", "brb pretending to care"]
    }

    global last_bot_reply

    if random.random() < ghosting_chance:
        ghost_reply = random.choice(["...", "seen.", ""])
        last_bot_reply = ghost_reply
        return ghost_reply

    if predicted_emotion and predicted_emotion in replies:
        reply = random.choice(replies[predicted_emotion])
    else:
        reply = random.choice(fallback_responses)

    last_bot_reply = reply
    return reply

if __name__ == "__main__":
    window = tk.Tk()
    window.title("Therabot: The Emotionally Unavailable AI")
    window.geometry("400x600")

    chat_frame = tk.Frame(window)
    chat_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    scrollbar = tk.Scrollbar(chat_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    chat_text = tk.Text(chat_frame, yscrollcommand=scrollbar.set, wrap=tk.WORD)
    chat_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.config(command=chat_text.yview)
    chat_text.config(state=tk.DISABLED)

    input_frame = tk.Frame(window)
    input_frame.pack(padx=10, pady=10, fill=tk.X)

    user_input = tk.Entry(input_frame)
    user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

    send_button = tk.Button(input_frame, text="Send")
    send_button.pack(side=tk.RIGHT)

    def send_message():
        global user_message_count, ghosted, ghost_counter
        user_msg = user_input.get()
        if user_msg.strip() == "":
            return
        user_message_count += 1
        chat_text.config(state=tk.NORMAL)
        chat_text.insert(tk.END, "You: " + user_msg + "\n")
        user_input.delete(0, tk.END)
        chat_text.insert(tk.END, "Therabot is typing...\n")
        chat_text.see(tk.END)

        def display_bot_reply(user_message):
            chat_text.config(state=tk.NORMAL)
            chat_text.delete("end-2l", "end-1l")
            bot_reply = generate_bot_reply(user_message)
            chat_text.insert(tk.END, f"Therabot: {bot_reply}\n")
            chat_text.config(state=tk.DISABLED)
            chat_text.see(tk.END)

        window.after(1500, lambda: display_bot_reply(user_msg))

    send_button.config(command=send_message)
    user_input.bind("<Return>", lambda event: send_message())
    window.mainloop()
