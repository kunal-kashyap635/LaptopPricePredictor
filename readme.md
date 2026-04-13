# 💻 Laptop Price Predictor

🚀 A Machine Learning project that predicts laptop prices based on hardware specifications like RAM, processor, storage, display, and more.

Built using **Python, Scikit-learn, XGBoost, Optuna, and Streamlit**

---

## ✨ Features

* 🔍 End-to-end ML pipeline (EDA → Feature Engineering → Model Training)
* ⚡ Hyperparameter tuning using **Optuna (AutoML approach)**
* 🧠 Multiple models tested (Linear, Tree-based, Boosting)
* 🏆 Best model: **XGBoost (R² ≈ 0.88)**
* 🌐 Interactive web app using **Streamlit**
* 💾 Model saved using **Pickle**
* 📊 Clean feature engineering and preprocessing

---

## 🗂️ Project Structure
```
LaptopPricePred/
│
├── data/                          # Dataset
├── model/                         # Saved models
├── env/                           # Virtual environment
│
├── app.py                         # Streamlit app
├── laptop-price-predictor.ipynb   # Main ML notebook
├── forecasting.ipynb              # Experiments
├── requirements.txt               # Dependencies
├── README.md                      # Documentation
└── .gitignore
```
---

## 📊 Dataset Features

* Company → Laptop brand
* TypeName → Type (Notebook, Gaming, etc.)
* Ram → RAM in GB
* Weight → Laptop weight
* Touchscreen → Yes/No
* Ips → IPS display
* ppi → Pixel density
* Cpu brand → Processor
* HDD → HDD storage
* SSD → SSD storage
* Gpu brand → GPU
* os → Operating system

---

## ⚙️ Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* XGBoost
* Optuna
* Streamlit

---

## 🧠 ML Pipeline

* Data Cleaning & Preprocessing
* Feature Engineering (PPI, Storage split)
* Log Transformation on target
* ColumnTransformer + Pipeline
* Optuna for model + hyperparameter tuning

---

## 🏆 Best Model

Model: XGBoost
R² Score: ~0.88

---

## 🚀 How to Run

### 1. Clone Repository

git clone https://github.com/your-username/laptop-price-predictor.git
cd laptop-price-predictor

---

### 2. Create Virtual Environment

python -m venv env

Activate:

Windows:
env\Scripts\activate

Mac/Linux:
source env/bin/activate

---

### 3. Install Dependencies

pip install -r requirements.txt

---

### 4. Run App

streamlit run app.py

---

## 🌐 App Usage

* Enter laptop specifications
* Click **Predict Price**
* Get instant price 💰

---

## 📈 Example

Input:
Brand: Dell
RAM: 8GB
SSD: 512GB
CPU: Intel i5

Output:
₹65,000 (approx)

---

## 💾 Model Saving

import pickle
pickle.dump(pipe, open('pipe.pkl', 'wb'))

---

## 🔮 Future Improvements

* SHAP explainability
* Streamlit deployment
* Better UI
* Confidence interval

---

## 🙌 Author

Kunal Kashyap

---

## ⭐ Support

If you like this project:
Star ⭐ the repo
Fork 🍴 it
Share feedback 💬

---

## 📌 Note

Replace this with your repo link before pushing:

https://github.com/your-username/laptop-price-predictor.git
