# 💰 YouTube Content Monetization Analytics

### Social Media Analytics Domain

An interactive Machine Learning application built to predict YouTube Ad Revenue. This project demonstrates a full data science pipeline, from Exploratory Data Analysis (EDA) and Feature Engineering to Model Deployment using Streamlit.

---

## 🎯 Project Objective
The goal of this project is to help content creators and media companies forecast potential income. By analyzing performance metrics like views and watch time alongside contextual factors like category and geography, the model provides an accurate estimate of a video's earnings.

## 🚀 Key Deliverables
1. **Predictive Model:** A Lasso Regression model optimized for revenue forecasting.
2. **Feature Engineering:** Creation of an `Engagement Rate` metric to capture viewer interaction quality.
3. **Streamlit App:** A live dashboard featuring:
   - User input sidebar for real-time predictions.
   - **Visual Analytics:** Bar charts and metric cards for data-driven insights.
   - **Model Logic:** Dynamic explanations of how device type and category affect revenue.

## 🛠️ Tech Stack & Skills
- **Python 3.12**
- **Data Handling:** Pandas, NumPy
- **Machine Learning:** Scikit-Learn (Linear Regression, Ridge Regression, Lasso Regression, Decision Tree, Random Forest, Regularization)
- **Deployment:** Streamlit
- **Model Persistence:** Joblib



## 📂 Project Files
- **app.py**: The main Python script for the Streamlit web application.
- **lasso_revenue_model.pkl**: The trained machine learning model.
- **model_columns.pkl**: The specific feature structure required for the model to process inputs correctly.
- **Content_Monetization_EDA_FE_ML.ipynb**: The technical notebook containing data cleaning, outlier detection, and model training.
- **requirements.txt**: List of Python libraries required to run the environment.

## 📊 Business Insights
This model identifies that **Watch Time** and **Engagement Rate** are superior predictors of revenue compared to simple view counts. It also accounts for CPM (Cost Per Mille) variations across different **Countries** and **Video Categories**, providing a realistic financial outlook for creators.

---


**Submitted by:** Vijay Sarathy K S
**Domain:** Social Media Analytics