import pandas as pd

df = pd.read_csv('../data/customer_feedback_large.csv')
print(df['sentiment'].value_counts())
