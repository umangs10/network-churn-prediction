# 📊 Telecom Customer Churn Prediction

A Machine Learning project that predicts whether a telecom customer is likely to **churn (leave the service)** or **stay**, based on key customer attributes. The project also includes a simple web application built using Flask for real-time predictions.

---

## 🚀 Project Overview

Customer churn is a critical problem in the telecom industry. Retaining existing customers is often more cost-effective than acquiring new ones. This project uses machine learning to analyze customer data and predict churn behavior.

---

## 🧠 Features

* Predicts customer churn using trained ML model
* Simple and interactive web interface
* Real-time prediction using user inputs
* Lightweight and easy to deploy

---

## 📂 Project Structure

```
telecom-churn-prediction/
│── app.py                 # Flask application
│── model.pkl             # Trained ML model
│── telecom_churn.csv     # Dataset
│── templates/
│   └── index.html        # Frontend UI
│── requirements.txt      # Dependencies
│── README.md             # Project documentation
```

---

## ⚙️ Technologies Used

* Python
* Flask
* NumPy
* Scikit-learn
* HTML & CSS

---

## 📊 Input Features

The model takes the following inputs:

* **Tenure** → Number of months the customer has stayed
* **Monthly Charges** → Monthly billing amount
* **Total Charges** → Total amount charged

---

## 🧪 Model Details

* Model trained on telecom customer dataset
* Supervised learning approach
* Outputs:

  * `Customer Will Churn`
  * `Customer Will Stay`

---

## ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/your-username/network-churn-prediction.git
cd network-churn-prediction
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Flask app

```bash
python app.py
```

### 4. Open in browser

```
http://127.0.0.1:5000/
```

---

## 💻 Web Interface

* Enter customer details
* Click **Predict**
* View churn prediction instantly

---

## 📈 Future Improvements

* Add more features (Contract type, Internet service, etc.)
* Improve model accuracy using advanced algorithms
* Deploy on cloud (Heroku / AWS / Render)
* Add user authentication and database

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit a pull request.

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

**Umang Singh**
Computer Science Student

---

## ⭐ Acknowledgment

* Telecom dataset inspiration from industry churn problems
* Open-source ML community

---
