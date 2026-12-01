# MailGuard AI — Company Email Spam Detection

A machine learning project that classifies email text as **Spam** or **Legitimate**. The project includes a Streamlit interface where users can enter an email subject and message and receive a prediction from a trained Multinomial Naive Bayes model.

> **Note:** This is an academic prototype, not a production email-security service. A “Legitimate” prediction does not guarantee that an email, sender, attachment, or link is safe.

## Project overview

The goal of this project is to explore how Natural Language Processing (NLP) and machine learning can be used to classify email messages.

The workflow includes:
1. Loading and inspecting the email dataset.
2. Removing repeated records.
3. Cleaning email text.
4. Converting text into numerical features using TF-IDF.
5. Training a Multinomial Naive Bayes classifier.
6. Evaluating the model on a held-out test set.
7. Using the saved model in a Streamlit application.

## Dataset

- **Dataset:** Spam Genuine Mail Contents Dataset
- **Kaggle dataset identifier:** `isuranga/spam-genuine-mail-contents-dataset`
- **Original records:** 100,000
- **Repeated records removed:** 24,830
- **Records after duplicate removal:** 75,170
- **Legitimate emails:** 39,784
- **Spam emails:** 35,386

The final dataset contains two classes: legitimate email (`0`) and spam email (`1`).

## Machine learning approach

### Text preprocessing

The application applies the same text-cleaning approach used for the trained model. It:
- Converts text to lowercase.
- Unescapes HTML entities.
- Removes URLs.
- Removes email addresses.
- Removes numbers.
- Normalizes repeated whitespace.

### Feature extraction

**TF-IDF (Term Frequency–Inverse Document Frequency)** converts email text into numerical features that can be used by the classifier.

- **TF-IDF feature count:** 11,286

### Classification algorithm

The project uses **Multinomial Naive Bayes**, a classification algorithm commonly used for text-classification tasks.

## Model evaluation

The recorded evaluation on the held-out test dataset is:

| Metric | Result |
|---|---:|
| Accuracy | 100% |
| Precision | 100% |
| Recall | 100% |
| F1-score | 100% |
| ROC-AUC | 100% |
| Test records | 11,251 |

These are the recorded results for this dataset and test split. They should not be interpreted as proof of 100% accuracy on new or real-world company emails. Repeated templates, similarities between messages, dataset composition, and possible overlap between related examples can affect generalization. Testing on a separate, independently collected dataset would provide a stronger estimate of real-world performance.

## Streamlit application

The application is named **MailGuard AI** and provides:

- An email analyzer for entering a subject and message.
- Spam and legitimate prediction result panels.
- Session-based analysis history.
- A CSV download of the current session's history.
- An About page describing the project and model workflow.

The history is stored in the active Streamlit session; it is not a permanent database.

## Technologies used

- Python
- Streamlit
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Multinomial Naive Bayes
- Joblib

## Repository contents

| File | Description |
|---|---|
| `app.py` | Streamlit application interface and prediction workflow |
| `spam_model.joblib` | Saved model bundle containing the trained model and TF-IDF vectorizer |
| `requirements.txt` | Python package dependencies |
| `model_versions.json` | Model-version metadata |

## Run the application locally

### 1. Clone the repository

```bash
git clone https://github.com/Dinethra13/company-email-spam-detection.git
cd company-email-spam-detection
```

### 2. Create and activate a virtual environment (recommended)

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser. Keep `spam_model.joblib` in the same directory as `app.py`.

## How to use

1. Open the **Email Analyzer** page.
2. Enter an email subject and message.
3. Select **Analyze email**.
4. Review the predicted category and its safety notice.
5. Open **Analysis History** to review predictions made during the current session or export them as CSV.

Use sample or non-confidential email text when testing this academic prototype.

## Limitations and future improvements

- Evaluate the model using a separately collected dataset to test generalization.
- Investigate possible duplicate or near-duplicate overlap across training and test data.
- Add more detailed model monitoring and evaluation.
- Consider persistent, privacy-conscious history storage if the application is extended.
- Improve robustness against unfamiliar wording and changing spam patterns.

## Author

**Dinethra Rodrigo**

GitHub: [@Dinethra13](https://github.com/Dinethra13)

---

This project was developed as part of an individual Foundation of AI project.
