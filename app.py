#Now we're going a build a streamlit application for model prediction.

# Importing important libraries

import streamlit as st
import joblib 
import pandas as pd 
import numpy as np


# Now load the model and columns we have saved through the notebook.

# For example : Model will derived as the 'Brain' and columns are the 'Neurons' of the brain.


model = joblib.load('lasso_revenue_model.pkl')
model_columns = joblib.load('model_columns.pkl')


# Now we need to create the interface for the streamlit app:


# App Header(Project Title):

st.set_page_config(page_title = "Youtube Revenue Predictor", layout = "wide")
st.title('💰 Youtube Content Monetization Prediction')
st.markdown("### Estimate your video's ad revenue based on performance metrics")


# Now we need to create the sidebar for input features:


st.sidebar.header('Input Video Metrics')


def user_input_features():

    views = st.sidebar.number_input("Views", min_value = 0, value = 10000)
    watch_time = st.sidebar.number_input("Watch Time (Minutes)", min_value = 0, value = 5000)
    likes = st.sidebar.number_input("Likes", min_value = 0, value = 500)
    comments = st.sidebar.number_input("Comments", min_value = 0, value = 50)
    subscribers = st.sidebar.number_input("Subscribers", min_value = 0, value = 1000)
    video_length = st.sidebar.slider("Video Length (Minutes)", 1, 60, 10)

   
    # Above we have did for numerical features:
    # Now we're going to make the sidebar for categorical features.

    category = st.sidebar.selectbox("Category", ["Entertainment", "Gaming", "Education", "Tech", "Lifestyle", "Music"])
    country = st.sidebar.selectbox("Country Code", ['AU', 'CA', 'DE', 'IN', 'UK', 'US'])
    device = st.sidebar.selectbox("Device", ["Mobile", "Desktop", "Tablet", "TV"])
    

    # Feature Engineering: Engagement Rate = (likes + comments) / views
    engagement_rate = (likes + comments) / views

    # Now create the base dictionary which can hold the above numerical user inputs:

    data = {
        'views' : views,
        'watch_time_minutes' : watch_time,
        'likes' : likes,
        'comments' : comments,
        'subscribers' : subscribers,
        'video_length_minutes' : video_length,
        'engagement_rate' : engagement_rate
    }
    return data, category, country, device

input_data, selected_category, selected_country, selected_device = user_input_features()



# Processing the input:

# The model needs exact features because it's trained based on that. For that we have saved a exact column file based on that.


# Now we need to create a dataframe filled with 0's for that features:

df_input = pd.DataFrame(columns = model_columns)
df_input.loc[0] = 0

# From the above we have the made the first row filled with 0.


# Now in the above feature loaded dataframe we need to fill the numerical features given as an input by the user.

for col in input_data.keys():
    if col in df_input.columns:
        df_input[col] = input_data[col]

# Now we have filled the numerical input columns in the dataframe.

# But we have encoded thing in the model. For that we need to make the categorical features in respect to encoded values.

# If the user select any category or device, the particular feature in the dataframe has to be converted into 1 and other category and device needs to assigned to 0.


category_column = f"category_{selected_category}"
country_column = f"country_{selected_country}"
device_column = f"device_{selected_device}"


if category_column in df_input.columns:
    df_input[category_column] = 1

if country_column in df_input.columns:
    df_input[country_column] = 1

if device_column in df_input.columns:
    df_input[device_column] = 1


# Now the final state prediction:

st.markdown('Prediction Results')

if st.button('Calculate Estimated Ad Revenue in US Dollars'):

# Call the lasso model for its prediction

    prediction = model.predict(df_input)


# Lets show the prediction in the success box:

    st.success(f"### Predicted Ad Revenue : ${prediction[0]:,.2f}")

# Now we need to create a strong insight based on model created in notebook.

    st.info("💡 **Model Insight:** Revenue is heavily influenced by **Watch Time** and **Engagement Levels** (Likes & Comments).")

# Now we're getting into normal visual thing how the features helps for the model to predict the results.

# Basic Visual Analytics and Insights:

    st.markdown('---')
    st.subheader('📊 Performance Analytics & Insights')

# Now we're going to create one small dataframe with features that're actually deriving the ad_revenue_usd:

    m1, m2, m3 = st.columns(3)

    m1.metric('Engagement Rate', f"{input_data['engagement_rate']:.2%}")
    m2.metric('Watch Time', f"{input_data['watch_time_minutes']} min")
    m3.metric('Video Category', selected_category)

# Now we're going to make a simple bar chart for engagement analysis:

# Engagement is mainly deriven by likes and comments with respect to views.

    
    st.write('### Engagement Breakdown (Likes vs Comments)')

    df_engagement = pd.DataFrame({
        'Metric' : ['Likes', 'Comments'],
        'Total Count' : [input_data['likes'], input_data['comments']]
    })

    st.bar_chart(df_engagement.set_index('Metric'))


# Dynamic Insight text:

    st.info(f"💡 **Insights:** In the **{selected_category}** category for users in **{selected_country}**, your revenue is driven by an engagement rate of **{input_data['engagement_rate']:.2%}**. High watch time on **{selected_device}** devices typically correlates with higher ad retention.")



    
else:
    st.write("Adjust the metrics in the sidebar and click the button to see the prediction.")



