import pandas as pd

def calculate_daily_return(data):
    """
    takes raw data and calculates the daily percentage return of the stock
    """
    df = data.copy()
    df['Daily_Return'] = df['Close'].pct_change() * 100
    return df

def calculate_sma(data, periods):
    """
    Calculates the simple moving average. used to see the long term trend
    """
    df = data.copy()
    for window in periods:
        column_name = f'SMA_{window}'
        df[column_name] = df['Close'].rolling(window=window).mean()
    return df




