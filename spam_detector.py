
import re


class SpamDetector:

    def __init__(self):
        self.model = None
        self.vectorizer = None

    def preprocess_message(self, message):

        message = message.lower()

        message = re.sub(r'[^a-zA-Z0-9\s]', '', message)

        message = re.sub(r'\s+', ' ', message)

        return message.strip()

    def predict_message(self, message):

        cleaned_message = self.preprocess_message(message)

        if self.model is None:
            if "winner" in cleaned_message or "prize" in cleaned_message:
                return "Spam"
            else:
                return "Ham"

        transformed_message = self.vectorizer.transform(
            [cleaned_message]
        )

        prediction = self.model.predict(transformed_message)

        if prediction[0] == 1:
            return "Spam"
        else:
            return "Ham"
