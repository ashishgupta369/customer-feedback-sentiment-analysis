import streamlit as st
import pandas as pd

df = pd.read_csv('../data/customer_feedback_large.csv')
st.title('Customer Feedback Sentiment Dashboard')
st.bar_chart(df['sentiment'].value_counts())
