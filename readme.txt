# 📰 Fake News Detection System using NLP

A machine learning-based web application that detects whether a news article is **Fake or Real** using Natural Language Processing (NLP) techniques and multiple classification models.

---

## 🚀 Project Overview

This project applies NLP and machine learning techniques to automatically classify news articles as fake or real. The system is trained on a labeled dataset and uses TF-IDF feature extraction combined with multiple machine learning algorithms.

A simple Flask web interface allows users to input news text and receive real-time predictions.

---

## 🎯 Objectives

- Build an end-to-end NLP classification pipeline
- Preprocess and clean real-world text data
- Compare multiple machine learning models
- Evaluate performance using standard metrics
- Deploy a working web-based demo

---

## 📊 Dataset

The dataset consists of two files:

- `Fake.csv` → Fake news articles
- `True.csv` → Real news articles

Each dataset includes:
- title
- text
- subject
- date

The datasets are combined and labeled:
- Fake → 0
- Real → 1

---

## 🧹 Preprocessing Steps

- Lowercasing text
- Removing punctuation and numbers
- Removing stopwords
- Merging title + text into a single feature
- Removing duplicates
- TF-IDF vectorization (max 5000 features)

---

## 🤖 Machine Learning Models

The following models were trained and compared:

- Logistic Regression
- SGD Classifier
- Passive Aggressive Classifier
- Multinomial Naive Bayes
- Bernoulli Naive Bayes
- Complement Naive Bayes
- Decision Tree
- Random Forest
- Extra Trees
- Linear SVM

---

## 🏆 Best Performing Models

| Model | Performance Insight |
|------|--------------------|
| Passive Aggressive | Highest accuracy |
| SGD Classifier | Very close second |
| Logistic Regression | Stable and strong baseline |

---

## 📈 Evaluation Metrics

Each model was evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

---

## 📊 Results Summary

Linear models performed best due to their efficiency in handling **high-dimensional sparse text data** created by TF-IDF vectorization.

Tree-based models performed slightly worse due to limitations with sparse feature spaces.

Naive Bayes models performed competitively due to their effectiveness in text classification problems.

---

## 🖥️ Web Application (Flask)

A simple web interface was built using Flask.

### Features:
- Input news article or headline
- Real-time prediction (Fake / Real)
- Clean and responsive UI

---

## 🧠 How It Works

1. User inputs news text
2. Text is cleaned and preprocessed
3. TF-IDF converts text into numerical features
4. Machine learning model predicts label
5. Result is displayed on the web interface

---

## ⚙️ Installation & Setup

```bash
git clone https://github.com/YOUR_USERNAME/Fake-News-Detector.git
cd Fake-News-Detector

pip install -r requirements.txt

python app.py
Then open:

http://127.0.0.1:5000

📁 Project Structure

Fake-News-Detector/
│
├── app.py
├── model.pkl
├── vectorizer.pkl
├── Fake.csv
├── True.csv
├── requirements.txt
├── FinalReport.docx
│
├── templates/
│   └── index.html

📌 Limitations
Model does not verify source credibility
Performance depends on dataset quality
Cannot detect sarcasm or context-heavy misinformation

🚀 Future Improvements
Use transformer models (BERT / RoBERTa)
Add fact-checking API integration
Deploy online (Render / HuggingFace Spaces)
Improve dataset diversity

👨‍💻 Authors
Lynn Nassar
Ziad Audi

📚 Technologies Used
Python
Scikit-learn
Pandas
NLTK
TF-IDF
Flask
HTML / CSS

⭐ Acknowledgements

Special thanks to our NLP course instructor, Dr. Ali Ballout and open-source datasets that made this project possible.
