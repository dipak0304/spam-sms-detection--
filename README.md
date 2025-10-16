# SMS Spam Detection Project

This is a small text classification project where I trained a model to detect whether a given SMS message is **spam** or **ham** (not spam)..

![developer](https://img.shields.io/badge/Developed%20By%20%3A-Dipak%20Bohara-red)
---

## Social Media
Any suggestion and feedback is welcome. You can message me on 

[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/dipak.bohara03/)
[![Facebook](https://img.shields.io/badge/Facebook-1877F2?style=for-the-badge&logo=facebook&logoColor=white)](https://www.facebook.com/dipakbohara006)




## Dataset
The dataset I used is the [SMS Spam Collection Dataset](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) from the UCI Machine Learning Repository.  
It contains around **5,500 SMS messages** labeled as spam or ham.  


## What I did
- Loaded and cleaned the dataset (lowercased text, removed stopwords, etc.)
- Did some simple exploration (counted spam vs ham, checked common words)
- Trained a couple of models (Naive Bayes and Logistic Regression)
- Evaluated the models using accuracy, precision, recall, and F1-score
- Picked the one that performed better
- Added a prediction script so you can test custom messages
- Bonus: built a small Flask API to expose the model


## Run
1. Clone the repo:
   ```bash
   git clone https://github.com/dipak0304/spam-sms-detection-.git
   cd spam-sms-detection-
