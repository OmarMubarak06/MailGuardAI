# 🛡️ MailGuard AI

### Intelligent Email Spam Detection Using Natural Language Processing & Machine Learning

MailGuard AI is a machine-learning application that analyzes the text of an email and predicts whether it is **Spam** (unwanted or suspicious) or **Ham** (legitimate). The project combines an NLP preprocessing pipeline, TF-IDF text representation, a trained classification model, and an interactive Streamlit interface.

The goal is to demonstrate how email text can be transformed into numerical features and used by a machine-learning model to support spam detection.

---

## ✨ Key Features

- **Email classification:** classify pasted email content as Spam or Ham.
- **Prediction confidence:** display the model's estimated probability for the predicted class.
- **Security dashboard:** show the number of emails analyzed during the current app session, including Spam and Ham counts.
- **Analysis history:** review recent classifications and clear the session history.
- **Project information:** view the project overview, selected model, reported evaluation accuracy, and developer information.
- **Saved model artifacts:** load the trained Random Forest model and its matching TF-IDF vectorizer without retraining every time the app starts.

## 🧠 How It Works

The application follows this workflow:

1. **Input:** the user pastes an email message into the Email Analyzer.
2. **Text cleaning:** the application lowercases the text, removes HTML tags, URLs, email addresses, non-letter characters, extra whitespace, and English stop words.
3. **Feature extraction:** the cleaned text is transformed into a numerical feature vector using the saved TF-IDF vectorizer.
4. **Prediction:** the trained Random Forest classifier predicts the email class.
5. **Confidence display:** the application displays the predicted class and the model's estimated probability for that class.
6. **Session tracking:** the result is added to the dashboard counters and the in-session analysis history.

> **Note:** The confidence value is the model's estimated probability, not a guarantee that an email is safe or that the prediction is correct. Do not use this demo as the sole basis for security decisions.

## 📚 Dataset

The project uses the **SpamAssassin Public Corpus**, containing email messages labeled as spam or legitimate (ham). Four compressed dataset archives are included in `MailGuardAI/datasets/`:

- `20030228_easy_ham.tar.bz2`
- `20030228_easy_ham_2.tar.bz2`
- `20030228_spam.tar.bz2`
- `20030228_spam_2.tar.bz2`

The dataset was used during the notebook-based exploration, preprocessing, training, and evaluation workflow. The Streamlit application uses the already-trained model files in the `models` directory.

## 🤖 Machine Learning Approach

### Text preprocessing and feature extraction

- **NLTK** is used to obtain English stop words.
- Regular expressions remove HTML tags, URLs, email addresses, and unwanted characters.
- **TF-IDF (Term Frequency–Inverse Document Frequency)** converts cleaned email text into numerical features. The notebook uses a vocabulary size of 10,000 features.

### Models evaluated

Four classification algorithms were compared in the notebook:

- Multinomial Naive Bayes
- Logistic Regression
- Linear Support Vector Machine (Linear SVM)
- Random Forest

### Evaluation results

The following values are reported by the project notebook on its test set:

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Multinomial Naive Bayes | 97.09% | 99.10% | 91.69% | 95.25% | 99.89% |
| Logistic Regression | 96.56% | 99.69% | 89.47% | 94.31% | 99.85% |
| Linear SVM | 98.41% | 99.42% | 95.57% | 97.46% | 99.91% |
| **Random Forest** | **98.77%** | **97.28%** | **98.89%** | **98.08%** | **99.95%** |

**Selected model: Random Forest.** It achieved the highest accuracy, recall, F1-score, and ROC-AUC among the four evaluated models in the notebook. The application loads this model from `models/spam_classifier.pkl`.

*These are the notebook's reported evaluation results; they should not be interpreted as a guarantee of performance on every real-world email or on data outside the test set.*

## 🖥️ Application Pages

| Page | Description |
|---|---|
| Dashboard | Displays total analyzed emails, detected spam, and legitimate emails for the current session. |
| Email Analyzer | Accepts email text and displays the Spam/Ham prediction and confidence. |
| Analysis History | Shows the results recorded during the current session and provides a Clear History action. |
| About Project | Summarizes the project, technologies, model performance, and developer profile. |

## 🛠️ Technologies Used

- **Python** — application and machine-learning workflow
- **Streamlit** — interactive web application
- **Scikit-learn** — TF-IDF and machine-learning algorithms
- **NLTK** — English stop-word processing
- **Pandas & NumPy** — data handling and numerical operations in the notebook
- **Matplotlib & Seaborn** — exploratory analysis and evaluation visualizations
- **Joblib** — saving and loading trained model artifacts

## 📁 Project Structure

```text
MailGuardAI-main/
├── README.md
└── MailGuardAI/
    ├── MailGuardAI-app.py
    ├── MailGuardAI.ipynb
    ├── MailGuardAI_Models.zip
    ├── developer_profile.jpg
    ├── requirements.txt
    ├── datasets/
    │   ├── 20030228_easy_ham.tar.bz2
    │   ├── 20030228_easy_ham_2.tar.bz2
    │   ├── 20030228_spam.tar.bz2
    │   └── 20030228_spam_2.tar.bz2
    └── models/
        ├── spam_classifier.pkl
        └── tfidf_vectorizer.pkl
```

## 🚀 Getting Started

### 1. Requirements

- Python 3.9 or later is recommended.
- `pip` installed.

### 2. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd MailGuardAI-main
```

If you downloaded the project as a ZIP file, extract it and open a terminal in the extracted `MailGuardAI-main` folder.

### 3. Open the application directory

```bash
cd MailGuardAI
```

### 4. Create and activate a virtual environment (recommended)

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 5. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Run MailGuard AI

```bash
streamlit run MailGuardAI-app.py
```

Streamlit will provide a local address in the terminal (usually `http://localhost:8501`). Open that address in your browser.

## 📦 Model Files

The application expects these two files to exist:

```text
MailGuardAI/models/spam_classifier.pkl
MailGuardAI/models/tfidf_vectorizer.pkl
```

Both files are included in the repository. They must be kept together because the classifier expects features produced by its corresponding TF-IDF vectorizer. The notebook `MailGuardAI.ipynb` documents the data preparation, model training, evaluation, and model-saving workflow.

## ⚠️ Current Scope & Limitations

- The application analyzes the email text pasted by the user; it does not connect to an email inbox or scan attachments.
- Analysis history and dashboard counters are stored in Streamlit session state. They are not a permanent database and may reset when the session ends or is restarted.
- The displayed confidence is a model estimate, not a security guarantee.
- The current interface is a demonstration/academic project, not a complete enterprise email-security product.
- The application downloads the NLTK English stop-word corpus when needed, so an internet connection may be required on the first run if the corpus is not already available locally.

## 👨‍💻 Developer

**Omar Mubarak**  
Second-Year Student — Faculty of Computer and Information Sciences, Ain Shams University  
Aspiring AI Engineer | Machine Learning Enthusiast

- GitHub: [OmarMubarak06](https://github.com/OmarMubarak06)
- LinkedIn: [Omar Mubarak](https://www.linkedin.com/in/omar-mubarak-558280384/)

---

<p align="center">
  Built with Python, NLP, and Machine Learning · MailGuard AI © 2026
</p>
