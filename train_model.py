import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report


# Load dataset
data = pd.read_csv(
    "data/SMSSpamCollection",
    sep="\t",
    header=None,
    names=["label", "message"]
)


# Convert labels into numbers
data["label"] = data["label"].map({
    "ham": 0,
    "spam": 1
})


# Separate messages and labels
X = data["message"]
y = data["label"]


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Convert text into numerical features
vectorizer = TfidfVectorizer()

X_train_vectorized = vectorizer.fit_transform(X_train)
X_test_vectorized = vectorizer.transform(X_test)


# Train machine learning model
model = MultinomialNB()

model.fit(X_train_vectorized, y_train)


# Evaluate model
predictions = model.predict(X_test_vectorized)

accuracy = accuracy_score(y_test, predictions)

print("Model Training Completed!")
print("Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=["Ham", "Spam"]
))


# Save model and vectorizer
with open("spam_model.pkl", "wb") as file:
    pickle.dump(model, file)


with open("vectorizer.pkl", "wb") as file:
    pickle.dump(vectorizer, file)


print("\nModel and vectorizer saved successfully!")