from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib

# Sample training data
training_data = {
    # Needy
    "I really need someone to talk to": "needy",
    "Please don’t leave me": "needy",
    "You’re the only one who understands me": "needy",
    "Can you stay with me?": "needy",
    "I just need someone right now": "needy",
    "Are you there?": "needy",
    "I don’t want to be alone": "needy",
    "Can we just talk a little more?": "needy",
    "Don’t go, please": "needy",
    "Please reply": "needy",
    "Why aren’t you answering me?": "needy",
    "I miss you": "needy",
    "You never text me first": "needy",
    "Why do you always ignore me?": "needy",
    "I just need attention": "needy",
    "Can't you just talk to me?": "needy",
    "I feel like I'm bothering you... am I?": "needy",
    "I just need someone to care": "needy",
    "I don’t want to lose you": "needy",
    "I hate when you're silent": "needy",
    "You're all I have right now": "needy",
    "Can you check in on me more?": "needy",
    "I always text first": "needy",
    "I need constant reassurance": "needy",
    "Do you still like me?": "needy",
    "Are you mad at me?": "needy",
    "Why don’t you love me anymore?": "needy",
    "I'm feeling really down": "sad",
    "I'm so happy today": "happy",
    "I'm anxious about my exams": "anxious",
    "I feel empty inside": "sad",
    "Life is amazing right now": "happy",
    "I'm stressed about work": "anxious",
    "Nothing makes sense anymore": "sad",
    "Everything's going great": "happy",
    "My heart is racing with worry": "anxious",
    "I feel like crying": "sad",
    "Nothing feels right anymore": "sad",
    "I’m just so tired of everything": "sad",
    "I don’t think I can do this anymore": "sad",
    "I feel like I’m falling apart": "sad",
    "Everything feels so empty": "sad",
    "I can’t stop thinking about how alone I feel": "sad",
    "Life just hurts lately": "sad",
    "I’m not okay": "sad",
    "Nobody understands me": "sad",
    "I feel like a burden": "sad",
    "I wish things were different": "sad",
    "Why does it always have to be like this?": "sad",
    "I feel invisible": "sad",
    "I don’t even know who I am anymore": "sad",
    "It’s like I’m stuck in a fog": "sad",
    "I miss the old me": "sad",
    "I just want to disappear": "sad",
    "I pretend to be fine, but I’m not": "sad",
    "Everything feels heavy": "sad",
    "I don’t feel anything anymore": "sad",
    "I’ve lost all motivation": "sad",
    "I feel so hopeless": "sad",
    "I’m tired of pretending": "sad",
    "Nothing matters anymore": "sad",
    "I feel like no one would notice if I vanished": "sad",
    "I cry myself to sleep sometimes": "sad",
    "I’m just going through the motions": "sad",
    "Hey": "casual",
    "Heyy": "casual",
    "Hi": "casual",
    "Hello": "casual",
    "What's up?": "casual",
    "You there?": "casual",
    "Okay": "casual",
    "Yeah": "casual",
    "Cool": "casual",
    "Hmm": "casual",
    "Alright": "casual",
    "Kk": "casual",
    "Yo": "casual",
    "Heya": "casual",
    "Heyyy": "casual",
    # Anxious
    "I can’t stop overthinking everything": "anxious",
    "I’m worried I’ll mess everything up": "anxious",
    "What if I fail?": "anxious",
    "I can’t focus, my mind’s racing": "anxious",
    "My chest feels tight": "anxious",
    "I feel like something bad is going to happen": "anxious",
    "Even small things are stressing me out": "anxious",
    "I can’t breathe properly when I think about it": "anxious",
    "My thoughts won’t stop spiraling": "anxious",
    "I’m scared but I don’t even know why": "anxious",
    "I keep checking my phone, expecting bad news": "anxious",
    "I feel restless and jittery": "anxious",
    "I’m afraid people are judging me": "anxious",
    "I have a weird feeling in my stomach": "anxious",
    "I can't relax no matter what I try": "anxious",
    "I'm scared I’ll embarrass myself": "anxious",
    "Everything feels like it’s too much": "anxious",
    "I’m anxious all the time, even when things are fine": "anxious",
    "Sometimes I can’t sleep because of my thoughts": "anxious",
    "I feel like I’m running out of time": "anxious",
    "I hate how I feel before any big event": "anxious",
    "I always assume the worst will happen": "anxious",
    "I get nervous just talking to people": "anxious",
    "My brain won’t shut up": "anxious",
    "I worry about stuff that hasn’t even happened": "anxious",
    "Even making small decisions is overwhelming": "anxious",
    "I feel like I’m about to explode": "anxious",
    "I’m constantly second guessing myself": "anxious",
    # Happy
    "I feel amazing today": "happy",
    "I'm so excited for what's coming": "happy",
    "Everything just feels right": "happy",
    "I'm smiling for no reason": "happy",
    "I can't stop laughing today": "happy",
    "I'm really enjoying life right now": "happy",
    "I'm proud of myself": "happy",
    "Today’s been such a good day": "happy",
    "I feel light and free": "happy",
    "I'm grateful for everything I have": "happy",
    "Everything is working out perfectly": "happy",
    "I finally achieved my goal": "happy",
    "I'm feeling super positive lately": "happy",
    "My energy is just so good today": "happy",
    "I'm surrounded by people I love": "happy",
    "I feel peaceful and content": "happy",
    "I’m vibing with the universe today": "happy",
    "I can’t believe how good life is": "happy",
    "I feel confident and strong": "happy",
    "I love how things are going right now": "happy",
    "Nothing can ruin my mood today": "happy",
    "I feel seen and appreciated": "happy",
    "I'm totally in my element": "happy",
    "Everything’s just falling into place": "happy",
    "I feel so lucky lately": "happy",
    "I'm finally at peace with myself": "happy",
    "This moment is perfect": "happy",
    "I'm feeling alive like never before": "happy",
    "I can’t stop dancing": "happy"
}



# Split into inputs and labels
X = list(training_data.keys())
y = list(training_data.values())

# Convert text to feature vectors
vectorizer = CountVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Train the model
model = MultinomialNB()
model.fit(X_vectorized, y)

# Save the model and vectorizer
joblib.dump(model, "therabot_model.pkl")
joblib.dump(vectorizer, "therabot_vectorizer.pkl")
import json

with open("training_data.json", "w") as f:
    json.dump(training_data, f)

print("Model trained and saved successfully!")