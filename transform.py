import pandas as pd
def transform(df):
    df = df.dropna()
    df['order_data'] = pd.to_datetime(df['order_data'],errors='coerce')
    df['revenue'] = df['amount'] * 1.18
    df = df.dropna()
    return df
