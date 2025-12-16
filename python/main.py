import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, precision_score, recall_score
import joblib

# -------------------------
# 1. Load & clean dataset
# -------------------------
df = pd.read_csv("data/spam.csv", encoding="latin-1")
df = df[['v1', 'v2']]
df.columns = ['label', 'text']

# Encode labels: ham=0, spam=1
label_encoder = LabelEncoder()
df['label_num'] = label_encoder.fit_transform(df['label'])

# -------------------------
# 2. Split dataset
# -------------------------
X_train, X_test, y_train, y_test = train_test_split(
    df['text'], df['label_num'], test_size=0.2, random_state=42)

# -------------------------
# 3. TF-IDF vectorization
# -------------------------
tfidf = TfidfVectorizer(stop_words='english')
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

print("Training TF-IDF shape:", X_train_tfidf.shape)
print("Testing TF-IDF shape:", X_test_tfidf.shape)

# -------------------------
# 4. Train Naive Bayes Model
# -------------------------
model = MultinomialNB()
model.fit(X_train_tfidf, y_train)

# -------------------------
# 5. Evaluate model
# -------------------------
y_pred = model.predict(X_test_tfidf)
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)

print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)

# -------------------------
# 6. Save model and vectorizer
# -------------------------
joblib.dump(model, "spam_model.pkl")
joblib.dump(tfidf, "tfidf_vectorizer.pkl")
print("Model saved successfully!")

# -------------------------
# 7. Interactive Spam Detector
# -------------------------
print("\n--- Interactive Spam Detector ---")
print("Type 'exit' to quit.")

while True:
    user_msg = input("\nEnter a message: ")
    if user_msg.lower() == "exit":
        print("Exiting Spam Detector. Goodbye!")
        break

    user_tfidf = tfidf.transform([user_msg])
    prediction = model.predict(user_tfidf)[0]
    result = "SPAM" if prediction == 1 else "HAM"
    print("Prediction:", result)
