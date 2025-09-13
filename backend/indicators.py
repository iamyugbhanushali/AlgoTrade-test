import pandas as pd

def rsi(series, period=14):
    delta = series.diff()
    up = delta.clip(lower=0)
    down = -1 * delta.clip(upper=0)
    ema_up = up.ewm(span=period, adjust=False).mean()
    ema_down = down.ewm(span=period, adjust=False).mean()
    rs = ema_up / ema_down
    rsi = 100 - (100 / (1 + rs))
    return rsi

def sma(series, period=20):
    return series.rolling(window=period, min_periods=period).mean()

def ema(series, period=20):
    return series.ewm(span=period, adjust=False).mean()

def volatility(series, window=20):
    return series.rolling(window=window).std()
