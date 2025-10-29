import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import sys
import os


# Importing path setups
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(project_root)
from src.data_loader import load_stock_data, get_nse_stock_list, get_stock_info
from src.analytics import calculate_daily_return, calculate_sma
from src.visualizations import plot_price_and_sma, plot_candlestick_chart
from config.constants import SMA_PERIODS, FUNDAMENTAL_METRICS


# Page configurations
st.set_page_config(
    page_title="Market Dashboard",
    page_icon="📈",
    layout="wide"
)
st.title("📈 Market Dashboard Analysis")


# Sidebar for user inputs
st.sidebar.header("User Input Features")
# Dropdown
stock_list = get_nse_stock_list()
ticker = st.sidebar.selectbox("Select Box Ticker:", stock_list)


# Date range input
end_date_default = datetime.now()
start_date_default = end_date_default - timedelta(days=730)

start_date = st.sidebar.date_input("Start date", start_date_default)
end_date = st.sidebar.date_input("End date", end_date_default)


if st.sidebar.button("Get Stock Data"):
    if not ticker:
        st.warning("Please select a stock ticker")
    elif start_date >= end_date:
        st.error("Error : Start date must be before the End date")
    else:
        ticker_symbol = ticker + ".NS"
        with st.spinner(f'Fetching data for {ticker}...'):
            data = load_stock_data(ticker_symbol, start_date, end_date)
            info = get_stock_info(ticker_symbol)
        
        if data is not None and info is not None:            
            data = calculate_daily_return(data)
            data = calculate_sma(data, SMA_PERIODS)

            st.success(f"Displaying data for {ticker}")  

            tab1, tab2, tab3, tab4 = st.tabs(["Today's Snapshot", "Price Charts", "Fundamentals", "Historical Data"])     

            
            #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
                # TODAY'S SNAPSHOTS
            #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

            with tab1: 
                st.subheader(f"{ticker} - Key Metrics")

                latest_data = data.iloc[-1]
                prev_day_data = data.iloc[-2] if len(data.index) > 1 else latest_data

                current_price = latest_data['Close'].item()
                prev_price = prev_day_data['Close'].item()

                price_change = current_price - prev_price
                percent_change = (price_change / prev_price) * 100 if prev_price != 0 else 0
                sma_50 = latest_data['SMA_50'].item()
                sma_200 = latest_data['SMA_200'].item()

                col1, col2, col3 = st.columns(3)
                col1.metric("Current Price", f"₹{current_price:.2f}", f"{price_change:.2f} ({percent_change:.2f}%)")

                if not pd.isna(sma_50):
                    col2.metric("50-Day SMA", f"₹{sma_50:.2f}")
                else:
                    col2.metric("50_Day SMA", "NA")
                    
                if not pd.isna(sma_200):
                    col3.metric("200-Day SMA",f"{sma_200:.2f}")
                else:
                    col3.metric("200-Day SMA", "NA")

            #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

                st.subheader(f"Today's Live Data")

                snap_col1, snap_col2, snap_col3, snap_col4 = st.columns(4)
                snap_col1.metric("Open", f"₹{info.get('open', 0):.2f}")
                snap_col2.metric("Day High", f"₹{info.get('dayHigh', 0):.2f}")
                snap_col3.metric("Day Low", f"₹{info.get('dayLow', 0):.2f}")
                snap_col4.metric("Previous Close", f"₹{info.get('previousClose', 0):.2f}")

                snap_col5, snap_col6, snap_col7, snap_col8 = st.columns(4)
                snap_col5.metric("VWAP", f"₹{info.get('volumeWeightedAveragePrice', 0):.2f}")
                snap_col6.metric("Volume", f"{info.get('volume', 0):,}")
                snap_col7.metric("52-Week High", f"₹{info.get('fiftyTwoWeekHigh', 0):.2f}")
                snap_col8.metric("52-Week Low", f"₹{info.get('fiftyTwoWeekLow', 0):.2f}")

            #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
                # PRICE CHARTS
            #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

            with tab2:
                st.subheader("Price History and Moving Averages")
                price_chart = plot_price_and_sma(data, ticker)
                st.plotly_chart(price_chart, use_container_width=True)

                st.subheader("CandleStick Chart")
                candlestick_chart = plot_candlestick_chart(data, ticker)
                st.plotly_chart(candlestick_chart, use_container_width=True)

            #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
                # FUNDAMENTALS
            #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

            with tab3:
                st.subheader("Business Summary")
                st.write(info.get('longBusinessSummary', 'No summary available'))

                st.subheader("Key Fundamental Metrics")
                f_col1, f_col2, f_col3 = st.columns(3)

                count = 0
                for key, label in FUNDAMENTAL_METRICS.items():
                    value = info.get(key, 'NA')
                    if isinstance(value, (int, float)):
                        if key == 'dividendYield':
                            value_str = f"{value * 100:.2f}%"
                        elif 'Cap' in label or 'Value' in label:
                            value_str = f"{value:,}"
                        else:
                            value_str = f"{value:.2f}"
                    else:
                        value_str = "NA"
                    
                    if count%3 == 0:
                        f_col1.metric(label, value_str)
                    elif count % 3 == 1:
                        f_col2.metric(label, value_str)
                    else:
                        f_col3.metric(label, value_str)
                    count += 1

            #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
                # HISTORICAL DATA
            #~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

            with tab4:
                st.subheader("Historical Data Table")
                st.dataframe(data)
                

        else:
            st.error(f"Failed to fetch the data for {ticker}. Please check the symbol")


