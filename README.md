# 📧 Spam Mail Detector

A Machine Learning web application that classifies emails as **Spam** or **Not Spam** using **Logistic Regression**, **TF-IDF Vectorization**, and **Natural Language Processing (NLP)**. The application is built with **Streamlit**, providing a simple and interactive user interface.

---

## 🚀 Features

* Detects whether an email is **Spam** or **Not Spam**
* Text preprocessing using NLP techniques
* TF-IDF feature extraction
* Logistic Regression classification model
* Confidence score for predictions
* Interactive web interface built with Streamlit

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Scikit-learn
* Pandas
* NumPy
* NLTK
* Pickle

---

## 📂 Project Structure

```text
Spam-Mail-Detector/
│── app.py
│── spam_model.pkl
│── tfidf_vectorizer.pkl
│── requirements.txt
│── README.md
│── .gitignore
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/Spam-Mail-Detector.git
```

Go to the project folder:

```bash
cd Spam-Mail-Detector
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

The application will open in your default web browser.

---

## 🧠 Machine Learning Workflow

1. Load the dataset
2. Data cleaning
3. Remove duplicates and missing values
4. Text preprocessing

   * Lowercase conversion
   * Remove special characters
   * Tokenization
   * Stopword removal
   * Stemming
5. TF-IDF Vectorization
6. Train-Test Split
7. Logistic Regression model training
8. Model evaluation
9. Save the trained model
10. Deploy with Streamlit

---

## 📊 Model Details

* **Algorithm:** Logistic Regression
* **Feature Extraction:** TF-IDF Vectorizer
* **Problem Type:** Binary Text Classification
* **Accuracy:** Approximately **96%** (may vary depending on the train/test split)

---

## 📧 Example

**Input**

```
Congratulations! You have won a free iPhone.
Click here to claim your reward.
```

**Prediction**

```
🚨 Spam
```

---

## 🔮 Future Improvements

* Support for multiple machine learning models
* Deep learning-based spam detection
* Email file (.eml) upload
* Prediction history
* Dark mode UI
* Email phishing detection

---

## 👨‍💻 Author

**Sangram Sen**

GitHub: https://github.com/imsangram02
