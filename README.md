# 📧 Email Spam Detection using Machine Learning

##  Problem Statement
Spam emails affect productivity and security by wasting time and often containing malicious content.
This project aims to automatically classify emails as **Spam** or **Ham (Not Spam)** using Machine Learning.

---

##  Objective
To build a lightweight and efficient **Email Spam Detection system** using:
- TF-IDF text vectorization
- Naive Bayes classification algorithm

The system achieves **90%+ accuracy** and can be extended for real-world applications.

---

##  Technologies Used
- Python
- Pandas
- Scikit-learn
- Naive Bayes (MultinomialNB)
- TF-IDF Vectorizer
- HTML, CSS, JavaScript (for frontend demo)

---

##  Project Structure
EMAIL-SPAM-DETECTOR/
│
├── index.html # Frontend UI (GitHub Pages)
├── style.css # Styling
├── script.js # Client-side logic
│
├── python/
│ └── main.py # Machine Learning model
│
├── data/
  └── spam.csv # Dataset

---

##  Dataset
- The dataset contains email messages labeled as **spam** or **ham**
- Source: SMS Spam Collection Dataset
- Total records: 5,572 messages

---

##  Methodology

###  Data Preprocessing
- Removed unnecessary columns
- Converted labels (ham → 0, spam → 1)
- Removed stopwords
- Converted text to numerical format using **TF-IDF Vectorization**

###  Train-Test Split
- 80% Training data
- 20% Testing data

###  Model Used
- **Multinomial Naive Bayes**

###  Evaluation Metrics
- Accuracy
- Precision
- Recall

---

##  Results
- **Accuracy:** ~96%
- **Precision:** 100%
- **Recall:** ~75%

This confirms that the model effectively identifies spam emails.

---

##  How to Run the Project (Python)

```bash
# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the model
python python/main.py
Live Website:
https://s-h-a-r-a-n.github.io/EMAIL-SPAM-DETECTOR/
