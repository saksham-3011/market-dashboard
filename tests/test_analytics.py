import pandas as pd
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.analytics import calculate_sma

def test_calculate_sma():
    data = {'Close' : [10,12,14,16,18]}
    df = pd.DataFrame(data)
    periods = [3]

    result_df = calculate_sma(df, periods)

    expected_sma_values = [None, None, 12.0, 14.0, 16.0]

    assert 'SMA_3' in result_df.columns
    assert pd.isna(result_df['SMA_3'][0])
    assert result_df['SMA_3'].iloc[-1]
