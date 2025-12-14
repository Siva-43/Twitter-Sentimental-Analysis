# Twitter Sentiment Analysis (Streamlit App)

This project is a **Machine Learning–based Twitter Sentiment Analysis web application** built using **Streamlit** and **scikit-learn**. The app loads a trained **pickle (`.pkl`) model** and predicts whether a given tweet expresses **positive or negative sentiment**.

The model is saved as a **scikit-learn Pipeline**, which includes both the **text vectorizer** and the **classifier**, ensuring smooth and error-free predictions.

---

## 🚀 Features

* Upload-free hosting of a trained ML model
* Real-time sentiment prediction for tweet text
* Clean and simple Streamlit UI
* Uses TF-IDF + Logistic Regression (or similar ML model)
* Production-ready and deployment-friendly

---

## 📁 Project Structure

```
twitter-sentiment/
│── app.py              # Streamlit web app
│── Model.pkl           # Trained ML pipeline (vectorizer + model)
│── model.ipynb         # Training notebook
│── requirements.txt    # Project dependencies
│── README.md           # Project documentation
```

---

## 🧠 Model Details

* **Input**: Raw tweet text (string)
* **Vectorization**: TF-IDF Vectorizer
* **Classifier**: Logistic Regression (or similar)
* **Output**:

  * `Positive 😊`
  * `Negative 😠`

The model was trained using a **Pipeline**, so no separate vectorizer file is required.

---

## 🖥️ How to Run the App Locally

### 1️⃣ Clone the repository

```bash
git clone <your-repo-url>
cd twitter-sentiment
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Streamlit app

```bash
streamlit run app.py
```

The app will open in your browser at:

```
http://localhost:8501
```

---

## ✍️ How to Use

1. Enter a tweet in the text box
2. Click **Analyze Sentiment**
3. View the predicted sentiment instantly

---

## ⚠️ Important Notes

* The model is loaded using `pickle`, which can execute arbitrary code.
* **Only use trusted model files**.
* This app is intended for educational and demo purposes.

---

## 🌐 Deployment

This app can be deployed easily on:

* **Streamlit Community Cloud**
* **Render**
* **Railway**
* **AWS / GCP**

For Streamlit Cloud:

1. Push the project to GitHub
2. Go to [https://share.streamlit.io](https://share.streamlit.io)
3. Select the repository and `app.py`
4. Deploy 🚀

---

## 📦 Requirements

```
streamlit
scikit-learn
pandas
numpy
```

---

## 📌 Future Improvements

* Add **Neutral sentiment**
* Show **prediction confidence score**
* Batch tweet analysis via CSV upload
* REST API using FastAPI
* Improved UI styling

---

## 👨‍💻 Author

Developed as a **Twitter Sentiment Analysis ML Project** using Python & Streamlit.

---

⭐ If you found this project useful, feel free to star the repository!
