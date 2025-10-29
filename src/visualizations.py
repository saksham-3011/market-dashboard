import plotly.graph_objects as go
from plotly.subplots import make_subplots

def plot_price_and_sma(data, ticker):
    """
    Creates line chart for the closing price and sma
    """
    fig = go.Figure()

    fig.add_trace(go.Scatter(x=data.index, y=data['Close'], mode='lines', name = 'Close Price'))
    fig.add_trace(go.Scatter(x=data.index, y=data['SMA_50'], mode='lines', name="50-Day SMA", line=dict(dash='dot')))
    fig.add_trace(go.Scatter(x=data.index, y=data['SMA_200'], mode='lines', name='200-Day SMA', line=dict(dash='dash')))

    fig.update_layout(
        title=f'{ticker} Price History',
        xaxis_title = 'Date',
        yaxis_title = 'Price (₹)',
        legend_title = 'Indicator'
    )

    return fig

def plot_candlestick_chart(data, ticker):
    """
    Creates an interactive candlestick chart
    """

    fig = go.Figure(data=[go.Candlestick(x=data.index,
                                         open=data['Open'],
                                         high=data['High'],
                                         low=data['Low'],
                                         close=data['Close'],
                                         name='CandleStick')])
    fig.update_layout(
        title=f"{ticker} Candlestick Chart",
        xaxis_title = 'Data',
        yaxis_title = 'Price (₹)',
        xaxis_rangeslider_visible=False
    )

    return fig

