from flask import Flask, render_template, request
import pickle
import re
import nltk
from nltk.corpus import stopwords

# Download stopwords if not already installed
nltk.download('stopwords')

app = Flask(__name__)

# Load trained model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

stop_words = set(stopwords.words("english"))

# Text preprocessing function
def clean_text(text):
    text = text.lower()
    text = re.sub(r'\W', ' ', text)
    text = re.sub(r'\d', ' ', text)
    text = re.sub(r'\s+', ' ', text)

    text = " ".join([
        word for word in text.split()
        if word not in stop_words
    ])

    return text


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = ""

    if request.method == "POST":

        news = request.form["news"]

        if news.strip() != "":

            cleaned = clean_text(news)

            vec = vectorizer.transform([cleaned])

            result = model.predict(vec)

            prediction = (
                "🟢 Real News"
                if result[0] == 1
                else "🔴 Fake News"
            )

        else:
            prediction = "Please enter some news text."

    return render_template(
        "index.html",
        prediction=prediction
    )


if __name__ == "__main__":
    app.run(debug=True)