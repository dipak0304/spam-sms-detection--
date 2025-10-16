import requests

url = "http://127.0.0.1:5000/predict"

# list of messages to test
messages = [
    "Congratulations, you won a free iPhone!",
    "Hey, are we still meeting tomorrow?",
    "URGENT! Your account has been compromised, login now!",
    "Lunch at 2 pm?",
    "You have won a free prize, claim at http://scam.com"
]

for msg in messages:
    resp = requests.post(url, json={"text": msg})
    print(f"{msg} -> {resp.json()['prediction']}")
