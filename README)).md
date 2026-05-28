# SymptomCare AI | Diagnostic Assistant

## Project Team
* **Developer 1:** Utkarsh Mishra    (Enrollment No:[EN23CS3011097])
* **Developer 2:** Utkarsh Choudhary (Enrollment No:[EN23CS3011096])
* **Developer 3:** Tinkesh Barapatre (Enrollment No:[EN23CS3011086])
* **Institution:** Medi-Caps University

---
## Platform Architecture
========================================================================================
1. OFFLINE PIPELINE (Model Training)
========================================================================================
[dis_sym_dataset_norm.csv] ---> (train.py) ---> Train Random Forest Classifier
                                                      │
                                                      ├──> [model.pkl] (Model Weights)
                                                      └──> [symptom_features.pkl] (Feature Order)

========================================================================================
2. ONLINE PIPELINE (Real-Time Diagnostic Request)
========================================================================================
[User Interface] (Selects Symptoms)
       │
       ▼ (POST JSON Payload: {'symptoms': ['fever', 'cough']})
[Flask API Backend (/predict)]
       │
       ▼ 
[Feature Mapping Engine] 
       │ ──> Loads [symptom_features.pkl]
       │ ──> Creates Binary Input Vector: Array([1, 0, 1, 0...])
       ▼
[Random Forest Inference Model]
       │ ──> Loads [model.pkl]
       │ ──> Computes Class Classifications & Predicts Highest Probability Confidence
       ▼
[Flask Route Formatter]
       │ ──> Formats string output (e.g., "Common Cold", Confidence: 87.5%)
       ▼ (Returns JSON Response)
[User Interface Dashboard] (Renders final card & saves to LocalStorage history)
========================================================================================

##  Project Description
**SymptomCare AI is designed to address this challenge by providing a structured, data-driven, and intuitive predictive health assistant. By bridging the gap between data science and healthcare accessibility, the system allows users to seamlessly identify symptoms and immediately receive a preliminary medical assessment driven by a trained machine learning classification engine.
In the modern healthcare landscape, early detection and preliminary understanding of medical symptoms are vital for improving patient outcomes and optimizing healthcare resources. Individuals experiencing mild or early-stage symptoms often resort to generic internet searches, which can lead to unnecessary panic (cyberchondria) due to unvetted information or a dangerous delay in seeking actual medical consultation.

---
## 🛠️ Technology Stack & Tools Used

- **Frontend:**
  - HTML5 & CSS3
  - **Tailwind CSS** (via CDN for dynamic, modern UI styling)
  - JavaScript (Fetch API, LocalStorage for persistence, and dynamic DOM manipulation)
  - Google Fonts (Plus Jakarta Sans)
- **Backend:**
  - **Python 3.x**
  - **Flask** (Lightweight web framework for routing and API endpoints)
- **Machine Learning & Data Processing:**
  - **Scikit-learn** (RandomForestClassifier for prediction modeling)
  - **Pandas** (Data manipulation and CSV ingestion)
  - **NumPy** (Vector processing for model inputs)
  - **Pickle** (For model serialization and feature persistence)

---

## ✨ Features and Functionalities Implemented

1. **Machine Learning Diagnostic Engine:** Uses a Random Forest model trained on comprehensive normalized medical data to deliver quick predictive analysis alongside a confidence percentage.
2. **Interactive Search & Dynamic Tags:** An auto-suggest search bar allowing users to find and select from 489 different symptoms. Selected symptoms are displayed as removable UI badges.
3. **Responsive Web Dashboard:** A sleek, fully responsive user interface featuring micro-animations, clear loading states, and accessible layouts.
4. **Local History Tracking:** Saves the last 5 diagnostic results locally using browser `LocalStorage`, enabling quick comparisons without re-entering data.
5. **Robust API Routing:**
   - `/` - Renders the main interface.
   - `/get_symptoms` - Dynamically serves the complete list of supported features to the frontend search engine.
   - `/predict` - Accepts user selections, builds a binary feature vector, and returns the machine learning prediction.

---

## 📂 Project Structure & Submission Directory

As per submission requirements, ensure your directory is named after your **Enrollment Number** and structured as follows:

```text
📂 [EN23CS3011097]                       <-- Rename folder to your Enrollment Number
│
├── 📂 static/                           <-- (If any static CSS/JS/Images are used locally)
├── 📂 templates/
│   └── index.html                       <-- Frontend UI Layout
│
├── 📂 screenshots/                      <-- Project execution screenshots / outputs
│   ├── dashboard_home.png
│   └── diagnostic_result.png
│
├── dis_sym_dataset_norm.csv             <-- Normalized Training Dataset
├── train.py                             <-- Model training script
├── app.py                               <-- Flask Web application server
├── model.pkl                            <-- Generated trained ML Model (After running train.py)
├── symptom_features.pkl                 <-- Generated Feature list (After running train.py)
├── Project_Report.pdf                   <-- Complete Project Documentation
└── README.md                            <-- This file

## Installation & Execution Steps
Follow these steps to set up and run the project locally on your system:

1. Prerequisites
Ensure you have Python 3.x installed on your computer. You can check your version using:

Bash
python --version
2. Install Required Dependencies
Open your terminal or command prompt inside the project directory and install the necessary libraries:

Bash
pip install flask pandas scikit-learn numpy
3. Train the Machine Learning Model
Before launching the web app, you must train the Random Forest Classifier on the dataset to generate the .pkl serialization files. Run the training script:

Bash
python train.py
Upon successful execution, you will see Success: 'model.pkl' and 'symptom_features.pkl' are ready. in your console.

4. Run the Flask Web Application
Once the model files are generated, initiate the web application backend using:

Bash
python app.py
5. Access the Project
Open your preferred web browser and navigate to the local address provided in the terminal output:

[http://127.0.0.1:5000/](http://127.0.0.1:5000/)