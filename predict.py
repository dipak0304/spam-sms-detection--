# src/predict.py

import pickle
from preprocess import clean_text

# load saved model + vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def predict_message(text):
    cleaned = clean_text(text)
    vec = vectorizer.transform([cleaned])
    prediction = model.predict(vec)[0]
    return prediction

if __name__ == "__main__":
    # test examples
    msg1 = "You won a free lottery ticket! Claim now."
    msg2 = "Hey, are we still meeting tomorrow at 5?"

    print(msg1, "->", predict_message(msg1))
    print(msg2, "->", predict_message(msg2))
