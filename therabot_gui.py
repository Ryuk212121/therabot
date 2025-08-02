import tkinter as tk
from tkinter import scrolledtext
from PIL import Image, ImageTk
from therabot import generate_bot_reply  # Make sure therabot.py is in same folder

def send_message():
    user_input = entry_box.get()
    if user_input.strip() == "":
        return

    entry_box.delete(0, tk.END)

    # User message frame
    user_frame = tk.Frame(chat_frame, bg="#121212")
    tk.Label(user_frame, image=user_avatar_img, bg="#121212").pack(side=tk.RIGHT, padx=4)
    tk.Label(
        user_frame, text=user_input, font=("Consolas", 11), bg="#00ff99",
        fg="#121212", width=35, wraplength=300, justify=tk.LEFT, anchor="e", padx=6, pady=4

    ).pack(side=tk.RIGHT, padx=4)
    user_frame.pack(anchor="e", pady=4, padx=10)

    root.update_idletasks()
    chat_canvas.yview_moveto(1.0)

    # Typing animation
    typing_label = tk.Label(chat_frame, text="Therabot is typing...", font=("Consolas", 10), fg="#888", bg="#121212")
    typing_label.pack(anchor="w", padx=10, pady=(0, 4))
    root.update_idletasks()
    chat_canvas.yview_moveto(1.0)

    def generate_and_display_reply():
        reply = generate_bot_reply(user_input)
        typing_label.destroy()

        # Bot message frame
        bot_frame = tk.Frame(chat_frame, bg="#121212")
        tk.Label(bot_frame, image=therabot_avatar_img, bg="#121212").pack(side=tk.LEFT, padx=4)
        tk.Label(
            bot_frame, text=reply, font=("Consolas", 11), bg="#ff4081",
            fg="#121212", wraplength=300, justify=tk.LEFT, anchor="w", padx=6, pady=4
        ).pack(side=tk.LEFT, padx=4)
        bot_frame.pack(anchor="w", pady=4, padx=10)

        root.update_idletasks()
        chat_canvas.yview_moveto(1.0)

    root.after(1000, generate_and_display_reply)

root = tk.Tk()
root.title("Therabot - Emotionally Unavailable AI")
root.geometry("620x700")
root.configure(bg="#1e1e1e")

therabot_avatar_img = ImageTk.PhotoImage(Image.open("therabot_avatar.png").resize((32, 32)))
user_avatar_img = ImageTk.PhotoImage(Image.open("user_avatar.png").resize((32, 32)))

# Chat window (Canvas + Scrollable Frame)
chat_canvas = tk.Canvas(root, bg="#121212", highlightthickness=0)
chat_frame = tk.Frame(chat_canvas, bg="#121212")
scrollbar = tk.Scrollbar(root, command=chat_canvas.yview)
chat_canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
chat_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
chat_canvas.create_window((0, 0), window=chat_frame, anchor="nw")
# Bottom frame to hold entry and send button
bottom_frame = tk.Frame(root, bg="#1e1e1e")
bottom_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=10)


def on_frame_configure(event):
    chat_canvas.configure(scrollregion=chat_canvas.bbox("all"))
chat_frame.bind("<Configure>", on_frame_configure)

# Entry box
entry_box = tk.Entry(
    bottom_frame, font=("Consolas", 11),
    bg="#2c2c2c", fg="#f0f0f0", insertbackground="#f0f0f0",
    borderwidth=0
)
entry_box.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 6))
entry_box.bind("<Return>", lambda event: send_message())

send_button = tk.Button(
    bottom_frame, text="send", command=send_message,
    bg="#3a3a3a", fg="#f0f0f0",
    borderwidth=0, font=("Consolas", 10)
)
send_button.pack(side=tk.RIGHT)



entry_box.bind("<Return>", lambda event: send_message())


root.mainloop()
