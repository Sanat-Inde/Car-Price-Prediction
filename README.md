# 🚗 Car Price Prediction — Machine Learning Web App

A **Machine Learning + Streamlit** application that predicts the **selling price of a used car** based on features like brand, year, fuel type, mileage, engine capacity, and more.

Designed as a clean, modern, and interactive demo for portfolio + showcase purposes.

---

## ✨ Features

✔ Predict car resale value using ML
✔ Beautiful UI with responsive gradients + SVG icon
✔ Real-world features (brand, km driven, power, seats, etc.)
✔ Interactive sliders + numeric input options
✔ Downloadable history as CSV
✔ Deployment-ready + beginner friendly

---

## 🧠 Model Overview

The model was trained on a real-world dataset containing car records.
Key input features include:

* Car Brand
* Year of Manufacture
* KM Driven
* Fuel Type
* Seller Type
* Transmission
* Owner Type
* Mileage (kmpl)
* Engine (cc)
* Max Power (bhp)
* Seats

The model outputs the **predicted selling price (₹)**.

---

## 🛠 Tech Stack

* Python 3.10+
* Streamlit
* Pandas
* NumPy
* Scikit-Learn
* Pickle

---

## 📂 Project Structure

```
Car-Price-Prediction/
├── app.py
├── model.pkl
├── cardetails.csv
├── requirements.txt
├── README.md
└── screenshots/
```

---

## 🚀 How to Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Car-Price-Prediction.git
cd Car-Price-Prediction
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv/Scripts/activate     # Windows
source venv/bin/activate  # Mac / Linux
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the App

```bash
streamlit run app.py
```

App opens at:

```
http://localhost:8501
```

---

## 🖼 Screenshots

> Add here after running locally
> Example:

`/screenshots/ui_home.png`
`/screenshots/prediction.png`

---

## 🌱 Future Enhancements

* Improve model accuracy
* Add visual analytics for features
* Cloud deployment (Streamlit Cloud / Render / HF Spaces)
* Mobile-friendly UI layout

---

## 👤 Author

**Sanat Inde**
Machine Learning & Computer Vision Enthusiast

---

## 📜 License

This project is for educational and portfolio showcase purposes.
