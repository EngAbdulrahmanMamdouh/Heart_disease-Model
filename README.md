# ❤️ Heart Disease Prediction System

### Machine Learning-Based Heart Disease Risk Prediction

An end-to-end Machine Learning project designed to predict the likelihood of heart disease based on patients' health indicators, lifestyle habits, and personal information.

The project combines data analysis, Machine Learning, and an interactive Streamlit web application to demonstrate how predictive models can support healthcare risk assessment.

---

## 🎯 Project Overview

The main objective of this project is to develop a predictive system that analyzes patient health information and estimates the likelihood of heart disease.

Users can enter different health-related parameters through an interactive interface, and the trained Machine Learning model provides a prediction along with an estimated risk probability.

## ✨ Key Features

- Data Cleaning and Preprocessing.
- Exploratory Data Analysis (EDA).
- Handling Missing Values.
- Feature Encoding and Transformation.
- Machine Learning Model Training.
- Model Prediction and Probability Estimation.
- Interactive Streamlit Web Application.
- Saving and Loading Trained Models using Joblib.

## 📊 Input Features

The application collects several health and lifestyle indicators, including:

| Feature | Description |
|---|---|
| BMI | Body Mass Index |
| Smoking | Smoking status |
| Alcohol Drinking | Heavy alcohol consumption status |
| Stroke | Previous stroke history |
| Diff Walking | Difficulty walking |
| Sex | Patient's sex |
| Age Category | Patient's age group |
| Race | Patient's race category |
| General Health | Overall health assessment |
| Physical Activity | Physical activity status |
| Asthma | Asthma history |
| Kidney Disease | Kidney disease history |
| Skin Cancer | Skin cancer history |

These features are processed and transformed to match the trained model's expected input format.

## ⚙️ Machine Learning Workflow

The project follows a structured Machine Learning pipeline:

1. **Data Collection:** Loading the heart disease dataset.
2. **Data Preprocessing:** Cleaning and preparing the data.
3. **Exploratory Data Analysis:** Exploring feature distributions and relationships.
4. **Feature Engineering:** Preparing and transforming input features.
5. **Model Training:** Training a classification model using the prepared dataset.
6. **Model Evaluation:** Assessing model performance using appropriate evaluation metrics.
7. **Model Serialization:** Saving the trained model using Joblib.
8. **Deployment:** Integrating the model into a Streamlit application.

## 🖥️ Interactive Web Application

The project includes a Streamlit application that allows users to interact with the trained Machine Learning model.

### Application Features

- User-friendly input interface.
- Personal and health information collection.
- Automatic input preprocessing.
- Heart disease prediction.
- Estimated risk probability.
- Clear prediction results.

### Prediction Results

The application provides two possible outcomes:

- 🟢 **Low Predicted Risk:** The model predicts a lower likelihood of heart disease.
- 🔴 **High Predicted Risk:** The model predicts a higher likelihood of heart disease.

## 🛠️ Technologies & Libraries

- **Python** – Main programming language.
- **Pandas** – Data manipulation and analysis.
- **NumPy** – Numerical computing.
- **Scikit-learn** – Machine Learning and model development.
- **Matplotlib** – Data visualization.
- **Seaborn** – Statistical visualization.
- **Streamlit** – Interactive web application.
- **Joblib** – Model saving and loading.
- **Jupyter Notebook** – Data analysis and model development.

## 📁 Project Structure

```text
Heart_disease-Model/
│
├── Heart Disease.ipynb
│
├── app.py
│
├── heart_disease_model.pkl
│
├── model (1).pkl
│
├── requirements.txt
│
└── README.md
```

## 🚀 Installation & Usage

### 1. Clone the Repository

```bash
git clone https://github.com/EngAbdulrahmanMamdouh/Heart_disease-Model.git
```

### 2. Navigate to the Project Directory

```bash
cd Heart_disease-Model
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will automatically open in your default web browser.

**Important:** Make sure that `heart_disease_model.pkl` is available in the project root directory.

## 🔮 Future Improvements

- Experiment with different Machine Learning algorithms.
- Improve prediction performance through hyperparameter tuning.
- Apply advanced feature selection techniques.
- Add more detailed model evaluation and visualizations.
- Improve the application interface and user experience.
- Deploy the application online.

## 👨‍💻 Author

**Abdulrahman Mamdouh**

Machine Learning Engineer | AI Enthusiast

- GitHub: [EngAbdulrahmanMamdouh](https://github.com/EngAbdulrahmanMamdouh)
- LinkedIn: [Abdulrahman Mamdouh](https://linkedin.com/in/abdulrahman-mamdouh-3ab8343bb/)

---

⭐ If you find this project interesting, feel free to explore the repository and give it a star!

**Disclaimer:** This project is developed for educational purposes only. Its predictions are not a substitute for professional medical diagnosis, advice, or treatment.
