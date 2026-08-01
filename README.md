# 🏠 House Price Prediction Using Linear Regression

## 📌 Project Overview

This project is a Machine Learning application that predicts house prices based on various housing features. The model is built using **Linear Regression** from Scikit-learn and deployed through an interactive **Streamlit** web application.

The application allows users to enter house-related information and instantly receive a predicted house price.

---

## 🚀 Features

* Predicts house prices using a trained Linear Regression model.
* Simple and interactive Streamlit user interface.
* Accepts real-time user input.
* Displays the predicted house price instantly.
* Trained model is saved using Joblib for fast predictions.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Joblib

---

## 📂 Dataset

The project uses the **Housing Dataset**, which contains information about houses and their corresponding prices.

### Input Features

* Average Area Income
* Average House Age
* Number of Rooms
* Number of Bedrooms
* Population

### Target Variable

* Price

---

## 🤖 Machine Learning Model

**Algorithm Used:**

* Linear Regression

### Workflow

1. Load the dataset.
2. Separate features and target variable.
3. Split the data into training and testing sets.
4. Train the Linear Regression model.
5. Evaluate the model using the R² Score.
6. Save the trained model using Joblib.
7. Use the saved model in the Streamlit application for predictions.

---

## 📁 Project Structure

```text
House_Price_Prediction/
│── app.py
│── training_model.py
│── housing.csv
│── house_pred.pkl
│── requirements.txt
│── README.md
│── .gitignore
```

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/House_Price_Prediction_Using_Linear_Regression.git
```

Move into the project folder:

```bash
cd House_Price_Prediction_Using_Linear_Regression
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## ▶️ Train the Model

Run:

```bash
python training_model.py
```

This will create:

```
house_pred.pkl
```

---

## ▶️ Run the Streamlit App

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 📊 Model Evaluation

The model performance is evaluated using the **R² Score**, which measures how well the model explains the variance in house prices.

---

## 💻 Application Interface

The Streamlit application allows users to enter:

* Average Area Income
* Average House Age
* Number of Rooms
* Number of Bedrooms
* Population

After clicking **Predict House Price**, the application displays the estimated house price.

---

## 📌 Future Improvements

* Add data visualization.
* Support multiple regression algorithms.
* Improve UI design.
* Deploy the application on Streamlit Community Cloud.
* Add input validation and error handling.

---

## 👨‍💻 Author

**Biki Debnath**

Final Year B.Tech (Computer Science & Engineering)

---

## 📄 License

This project is developed for educational and learning purposes.
