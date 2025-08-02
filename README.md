Therabot 🧠💬



Therabot is a simple emotional support chatbot built with Python. It uses a machine learning model to classify user messages by emotion and respond with supportive or contextually appropriate replies. The GUI is created with Tkinter and provides a minimalistic approach to design, just like the responses of the bot.



Features



Emotion classification using Naive Bayes



Fuzzy matching for better understanding of user input



Scrollable chat interface with styled bubbles



Message alignment (user → right, bot → left)



Easy-to-use standalone app (via PyInstaller)



Files



therabot.py – Contains the trained model and response generation logic



therabot\_gui.py – Tkinter GUI application for chatting with Therabot



training\_data.json – Emotion-labeled training data



therabot\_model.pkl – Pretrained model (generated from training data)



README.md – This file!



requirements.txt – List of required Python libraries



Setup Instructions



Clone the repo or download the files.



Install dependencies:

pip install -r requirements.txt



Run the GUI:

python therabot\_gui.py



(Optional) To retrain the model:

python train\_model.py



Packaging as a Desktop App



To create an executable (Windows only):



Install pyinstaller:

pip install pyinstaller



Build the app:

pyinstaller --noconsole --onefile therabot\_gui.py



Make sure required files like therabot\_model.pkl and training\_data.json are in the correct relative paths.



License



MIT License

