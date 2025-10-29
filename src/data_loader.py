import pandas as pd
import yfinance as yf
import os
import streamlit as st
from config.constants import FALLBACK_STOCK_LIST

@st.cache_data
def load_stock_data(ticker, start_date, end_date):
    """Fetches historical stock data from Yahoo Finance."""
    try:
        data = yf.download(ticker, start=start_date, end=end_date, progress=False)
        if data.empty:
            print(f"No data found for ticker '{ticker}'.")
            return None
        
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.droplevel(1)

        return data
    
    except Exception as e:
        print(f"An error occurred: {e}")
        return None


def get_nse_stock_list():
    """
    Reads the list of NSE stocks. Returns a list of stock symbols
    """
    try:
        # csv_path = r"C:\Users\agarw\OneDrive\Desktop\Market Dashboard\data\raw\nse_stocks.csv"
        script_dir = os.path.dirname(__file__)
        csv_path = os.path.join(script_dir, '..', 'data', 'raw', 'nse_stocks.csv')

        df = pd.read_csv(csv_path)
        df['Symbol'] = df['Symbol'].str.strip().str.strip("'\"")
        return df['Symbol'].tolist()
    except FileNotFoundError:
        print(f"Error : Could not find the file at the hardcoded path: {csv_path}")
        return FALLBACK_STOCK_LIST
    

@st.cache_data
def get_stock_info(ticker):
    """
    Fetches the .info dictionary (which contains live data) for a stock
    """
    try:
        stock = yf.Ticker(ticker)
        return stock.info
    except Exception as e:
        print(f"Error fetching .info for {ticker} : {e}")
        return None
    
