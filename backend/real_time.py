import matplotlib.pyplot as plt

from parser import FriendlyStrategyParser, StrategyParserError
from data_service import fetch_data
from indicators import rsi, sma, ema, volatility
from backtester import run_backtest
from report import generate_backtest_report

def main():
    parser = FriendlyStrategyParser()

    # Get user input for a natural language strategy
    user_text = input("Enter your trading strategy (e.g. 'Buy when RSI below 30 and sell when RSI above 70'): ")

    try:
        parsed = parser.parse(user_text)
        rules = parsed["rules"]
        risk_profile = parsed.get("risk_profile", None)
        print("Parsed Rules:", rules)
        if risk_profile:
            print("Risk Profile:", risk_profile)
    except StrategyParserError as e:
        print(f"Error parsing strategy: {e}")
        return

    # Ask for symbol and dates
    symbol = input("Enter stock symbol (default AAPL): ").strip().upper() or "AAPL"
    start_date = input("Enter start date (YYYY-MM-DD) (default 2020-01-01): ").strip() or "2020-01-01"
    end_date = input("Enter end date (YYYY-MM-DD) (default 2021-01-01): ").strip() or "2021-01-01"

    # Fetch data
    try:
        df = fetch_data(symbol, start_date, end_date, interval="1d")
    except Exception as e:
        print(f"Error fetching data for {symbol}: {e}")
        return

    # Compute required indicators used in rules
    indicators_needed = {rule["indicator"] for rule in rules}
    if "rsi" in indicators_needed:
        df["rsi"] = rsi(df["close"], period=14)
    if "sma" in indicators_needed:
        df["sma"] = sma(df["close"], period=20)
    if "ema" in indicators_needed:
        df["ema"] = ema(df["close"], period=20)
    if "volatility" in indicators_needed:
        df["volatility"] = volatility(df["close"], window=20)

    # Run backtest
    results = run_backtest(df, rules)

    # Output results summary
    print(f"\nBacktest results for {symbol} from {start_date} to {end_date}:")
    print(f"Final portfolio value: ${results['final_value']:.2f}")
    print(f"Total P&L: ${results['pnl']:.2f}")
    print(f"Sharpe Ratio: {results['sharpe']:.2f}")
    print(f"Max Drawdown: {abs(results['max_drawdown'])*100:.2f}%")
    print(f"Trades executed: {len(results['trades'])}")

    # Plot equity curve
    results["equity_curve"].plot(title=f"Equity Curve - {symbol}")
    plt.show()

    # Detailed report
    report = generate_backtest_report(results)
    print("\nBacktest Report:\n", report)


if __name__ == "__main__":
    main()
