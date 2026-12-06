
# Planetary Defense Analytics

## Project Overview
This project uses Machine Learning to analyze asteroid properties and predict potentially hazardous asteroids.

## Objectives
- Classify asteroids as Potentially Hazardous (PHA) or Non-PHA.
- Predict asteroid diameter using Machine Learning.
- Build an interactive Streamlit web application.

## Dataset
NASA asteroid dataset containing orbital and physical properties.

## Machine Learning Models

### Classification
1. Logistic Regression
2. Random Forest Classifier
3. XGBoost Classifier

### Regression
1. Linear Regression
2. Random Forest Regressor
3. XGBoost Regressor

## Best Model Results

### PHA Classification
XGBoost Classifier

### Diameter Prediction
Random Forest Regressor
- MAE: 0.4206 km
- RMSE: 2.5881 km
- R2 Score: 0.9336

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Imbalanced-learn
- Streamlit
- Matplotlib
- Seaborn

## Application
Interactive Streamlit application for asteroid classification and diameter prediction.

## How to Run

Install dependencies:

pip install -r requirements.txt

Run application:

streamlit run app.py

## Project Structure

- dataset/
- notebooks/
- models/
- app.py
- requirements.txt
- README.md
