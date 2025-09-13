import matplotlib.pyplot as plt
from data_service import fetch_data
from indicators import rsi
from backtester import run_backtest
from report import generate_backtest_report 


# Load historical data (from Yahoo or your CSVs)
df = fetch_data("AAPL", "2020-01-01", "2021-01-01", "1d")
df["rsi"] = rsi(df["close"], period=14)

# Define strategy rules
rules = [
    {"indicator": "rsi", "operator": "<", "value": 30, "action": "buy"},
    {"indicator": "rsi", "operator": ">", "value": 70, "action": "sell"},
]

# Run backtest
results = run_backtest(df, rules)

# Print summary
print("Final Value:", results["final_value"])
print("PnL:", results["pnl"])
print("Sharpe:", results["sharpe"])
print("Max Drawdown:", results["max_drawdown"])
print("First 5 trades:", results["trades"][:5])

report = generate_backtest_report(results)
print(report)

# Plot equity curve
results["equity_curve"].plot(title="Equity Curve")
plt.show()

