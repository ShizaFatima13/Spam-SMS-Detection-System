# 📩 Spam SMS Detection System

## Project Overview

The Spam SMS Detection System is a Machine Learning-based application developed to identify unwanted and suspicious SMS messages.

The system analyzes text messages and classifies them into two categories:

- **Spam:** Unwanted or suspicious messages.
- **Ham:** Genuine and legitimate messages.

It provides a simple interface where users can create accounts, log in, check SMS messages, and view their prediction history.

## Features

- User Registration and Login
- Secure Password Hashing
- SMS Spam Detection
- Machine Learning-based Predictions
- Prediction History
- Search and Filter Options
- Date and Time Recording
- Interactive Dashboard
- User-Specific Data Storage

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main Programming Language |
| Streamlit | User Interface |
| SQLite | Database Management |
| Pandas | Data Handling |
| NumPy | Numerical Operations |
| Scikit-learn | Machine Learning |
| Matplotlib | Data Visualization |
| Seaborn | Data Visualization |

## Machine Learning Algorithm

This project uses the **Multinomial Naive Bayes** algorithm for SMS classification.

### TF-IDF Vectorizer

TF-IDF (Term Frequency-Inverse Document Frequency) converts text messages into numerical features that the machine learning model can understand.

### Multinomial Naive Bayes

The trained model analyzes these numerical features and predicts whether a message is Spam or Ham.

## Dataset

The project uses the SMS Spam Collection dataset from the UCI Machine Learning Repository.

Dataset: https://archive.ics.uci.edu/dataset/228/sms+spam+collection

The dataset is used to train and evaluate the machine learning model.

## Project Structure

```text
Python ML Project/
│
├── data/
│   └── SMSSpamCollection
│
├── pages/
│   ├── 1_Home.py
│   ├── 2_Spam_Detector.py
│   ├── 3_History.py
│   └── 4_About.py
│
├── app.py
├── auth.py
├── database.py
├── spam_detector.py
├── train_model.py
├── spam_model.pkl
├── vectorizer.pkl
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ShizaFatima13/Spam-SMS-Detection-System
```

### 2. Open the Project Folder

```bash
cd "Python ML Project"
```

### 3. Create a Virtual Environment

```bash
python -m venv myenv
```

### 4. Activate the Environment

For Windows:

```bash
myenv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

## Model Training (Optional)

To train the machine learning model again using the provided dataset, run:

```bash
python train_model.py
```

This generates the trained model and TF-IDF vectorizer files.

## How to Use

1. Open the application.
2. Create a new account or log in.
3. Navigate to the Spam Detector page.
4. Enter an SMS message.
5. Click the Check Message button.
6. View the prediction result.
7. Visit Prediction History to see previous results.

## Database

The application uses SQLite to store:

- User account information
- Hashed passwords
- SMS messages
- Prediction results
- Prediction date and time

The database is created automatically when the application starts.

## Project Purpose

The purpose of this project is to demonstrate how Machine Learning and Python can be used to solve a real-world text classification problem through a simple web application.

---

**Spam SMS Detection System**

Machine Learning Academic Project