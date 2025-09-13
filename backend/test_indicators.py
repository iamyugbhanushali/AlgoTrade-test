import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from indicators import rsi, sma, ema, volatility

# Download data (example: AAPL)
df = yf.download("AAPL", start="2022-01-01", end="2025-09-01")
df = df.reset_index()
df['RSI'] = rsi(df['Close'])
df['SMA_20'] = sma(df['Close'])
df['EMA_20'] = ema(df['Close'])
df['Volatility_20d'] = volatility(df['Close'])

# For highlighting conditions:
def rsi_label(value):
    if value < 30:
        return f"{value:.1f}   (oversold)"
    elif value > 70:
        return f"{value:.1f}   (overbought)"
    else:
        return f"{value:.1f}"

def vol_label(value):
    return f"{value:.4f}   ({value*100:.2f}%)" if pd.notnull(value) else ""

# Prepare output tables
df_rsi = df[['Date', 'RSI']].dropna().copy()
df_rsi['RSI'] = df_rsi['RSI'].apply(rsi_label)
print("\nRSI Table:")
print(df_rsi.tail(10).to_string(index=False))

df_sma = df[['Date', 'Close', 'SMA_20']].copy()
print("\nSMA Table:")
print(df_sma.tail(10).to_string(index=False))

df_ema = df[['Date', 'Close', 'EMA_20']].copy()
print("\nEMA Table:")
print(df_ema.tail(10).to_string(index=False))

df_vol = df[['Date', 'Volatility_20d']].copy()
df_vol['Volatility_20d'] = df_vol['Volatility_20d'].apply(vol_label)
print("\nVolatility (20d) Table:")
print(df_vol.tail(10).to_string(index=False))

# Plot indicators
fig, axs = plt.subplots(3, 1, figsize=(12, 10), sharex=True)

# Price and SMA/EMA
axs[0].plot(df['Date'], df['Close'], label='Close')
axs[0].plot(df['Date'], df['SMA_20'], label='SMA 20')
axs[0].plot(df['Date'], df['EMA_20'], label='EMA 20')
axs[0].set_ylabel('Price')
axs[0].legend()

# RSI
axs[1].plot(df['Date'], df['RSI'], label='RSI', color='g')
axs[1].axhline(70, color='r', linestyle='--', lw=1)
axs[1].axhline(30, color='b', linestyle='--', lw=1)
axs[1].set_ylabel('RSI')
axs[1].legend()

# Volatility
axs[2].plot(df['Date'], df['Volatility_20d'] * 100, label='20d Volatility (%)', color='m')
axs[2].set_ylabel('Volatility (%)')
axs[2].legend()

plt.tight_layout()
plt.show()
