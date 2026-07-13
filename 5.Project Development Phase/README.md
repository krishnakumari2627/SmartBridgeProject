# 🏦 Smart Lender

## AI Powered Loan Approval Prediction System

Smart Lender is a machine learning-based web application designed to predict whether a loan application is likely to be approved or not approved.

The system analyzes applicant information such as income, loan amount, credit history, education, employment status, and property area to generate an instant loan eligibility prediction.

The machine learning model is integrated with a modern Flask web application to provide a simple, fast, and user-friendly prediction experience.

---

## 📌 Project Overview

Traditional loan approval processes may require significant manual verification and time.

Smart Lender demonstrates how Machine Learning can assist in the initial loan eligibility assessment process by analyzing historical loan application data and identifying patterns associated with loan approval.

The system accepts applicant details through a modern web interface and displays one of the following predictions:

- ✅ LOAN APPROVED
- ❌ LOAN NOT APPROVED

> This project is developed for educational purposes. The prediction should not be considered an actual financial or lending decision.

---

## ✨ Key Features

- AI-based loan approval prediction
- Modern banking-style user interface
- Glassmorphism design
- Responsive web layout
- Mandatory field validation
- Prevention of invalid negative values
- Instant prediction results
- Approved and not-approved result cards
- Error handling
- Flask and Machine Learning integration

---

## 🤖 Machine Learning Model

The project uses a Logistic Regression classification model.

### Model Details

| Property | Details |
|---|---|
| Algorithm | Logistic Regression |
| Dataset Records | 614 |
| Input Features | 11 |
| Train-Test Split | 80:20 |
| Test Accuracy | Approximately 79% |
| Model File | `loan_prediction_model.pkl` |

---

## 📊 Input Features

The model uses the following 11 features:

1. Gender
2. Marital Status
3. Dependents
4. Education
5. Self Employment Status
6. Applicant Income
7. Co-Applicant Income
8. Loan Amount
9. Loan Amount Term
10. Credit History
11. Property Area

---

## 🛠️ Technologies Used

### Machine Learning

- Python
- Pandas
- Scikit-learn
- Joblib

### Backend

- Flask

### Frontend

- HTML5
- CSS3
- JavaScript
- Bootstrap
- Font Awesome

### Development Tools

- Visual Studio Code
- Jupyter Notebook

---

## 📁 Project Structure

```text
SMART LENDER/
│
├── app/
│   ├── static/
│   │   ├── images/
│   │   │   └── logo.png
│   │   ├── script.js
│   │   └── style.css
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   └── app.py
│
├── Dataset/
│   └── train.csv
│
├── models/
│   └── loan_prediction_model.pkl
│
├── notebook/
│   └── Smart_Lender.ipynb
│
├── requirements.txt
└── README.md