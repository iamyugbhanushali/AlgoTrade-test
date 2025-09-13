import pandas as pd

def detect_market_regimes(df):
    """
    Detect market regimes: 'Bull', 'Bear', 'Sideways', 'HighVol'
    Basic heuristic example using returns and volatility.
    """
    df = df.copy()
    df['returns'] = df['close'].pct_change()
    df['volatility'] = df['returns'].rolling(window=20).std()
    df['trend'] = df['close'].rolling(window=50).apply(lambda x: x[-1] > x[0], raw=True).astype(bool)

    regimes = []
    for i, row in df.iterrows():
        vol = row['volatility']
        trend = row['trend']
        ret = row['returns']

        if pd.isna(vol) or pd.isna(trend):
            regimes.append('Unknown')
            continue

        if vol > 0.03:  # high volatility threshold (adjustable)
            regimes.append('HighVol')
        elif trend:
            regimes.append('Bull')
        else:
            regimes.append('Bear')

    return pd.Series(regimes, index=df.index, name='regime')
