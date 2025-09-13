# import matplotlib.pyplot as plt
# from data_service import fetch_data
# from indicators import rsi
# from backtester import run_backtest
# from report import generate_backtest_report 
# from parser import FriendlyStrategyParser



# # Load historical data (from Yahoo or your CSVs)
# df = fetch_data("AAPL", "2020-01-01", "2021-01-01", "1d")
# df["rsi"] = rsi(df["close"], period=14)

# # Define strategy rules
# rules = [
#     {"indicator": "rsi", "operator": "<", "value": 30, "action": "buy"},
#     {"indicator": "rsi", "operator": ">", "value": 70, "action": "sell"},
# ]

# # Run backtest
# results = run_backtest(df, rules)

# # Print summary
# print("Final Value:", results["final_value"])
# print("PnL:", results["pnl"])
# print("Sharpe:", results["sharpe"])
# print("Max Drawdown:", results["max_drawdown"])
# print("First 5 trades:", results["trades"][:5])

# # Plot equity curve
# results["equity_curve"].plot(title="Equity Curve")
# plt.show()

# report = generate_backtest_report(results)
# print(report)


# ###################################################################################################


# import matplotlib.pyplot as plt
# from data_service import fetch_data
# from indicators import rsi, sma, ema, volatility
# from backtester import run_backtest
# from report import generate_backtest_report
# from parser import FriendlyStrategyParser, StrategyParserError

# def main():
#     # Fetch historical data for AAPL
#     df = fetch_data("AAPL", "2020-01-01", "2021-01-01", "1d")

#     # Compute needed indicators
#     df["rsi"] = rsi(df["close"], period=14)
#     df["sma"] = sma(df["close"], period=20)
#     df["ema"] = ema(df["close"], period=20)
#     df["volatility"] = volatility(df["close"], window=20)

#     # Get natural language strategy input from user
#     strategy_text = input("Enter your trading strategy in natural language (e.g., 'Buy when RSI below 30 and sell when RSI above 70'): ")

#     # Parse the input to JSON rules
#     parser = FriendlyStrategyParser()
#     try:
#         parsed = parser.parse(strategy_text)
#     except StrategyParserError as e:
#         print(f"Error parsing strategy: {e}")
#         return

#     print("\nParsed Rules and Risk Profile:")
#     print(parsed)

#     rules = parsed.get("rules", [])
#     if not rules:
#         print("No tradable rules parsed. Exiting.")
#         return

#     print("\nRules sent for backtesting:")
#     for rule in rules:
#         print(rule)

#     # Run backtest
#     results = run_backtest(df, rules)

#     # Print summary output
#     print("\nBacktest Results:")
#     print(f"Final portfolio value: ${results['final_value']:.2f}")
#     print(f"Total PnL: ${results['pnl']:.2f}")
#     print(f"Sharpe ratio: {results['sharpe']:.2f}")
#     print(f"Max drawdown: {results['max_drawdown']:.2%}")
#     print(f"Number of trades executed: {len(results['trades'])}")
#     if results['trades']:
#         print("First 5 trades:")
#         for trade in results['trades'][:5]:
#             print(trade)

#     # Generate detailed report
#     report = generate_backtest_report(results)
#     print("\nDetailed Backtest Report:\n")
#     print(report)

#     # Plot equity curve
#     results["equity_curve"].plot(title="Equity Curve")
#     plt.show()

# if __name__ == "__main__":
#     main()





#######################################################################################################





# import matplotlib.pyplot as plt

# from data_service import fetch_data
# from indicators import rsi, sma, ema, volatility
# from parser import FriendlyStrategyParser, StrategyParserError
# from report import generate_backtest_report
# from strategy import run_dual_backtest, generate_explanation

# def main():

#     # Fetch data
#     df = fetch_data("AAPL", "2020-01-01", "2021-01-01", "1d")

#     # Compute indicators (all for safety)
#     df["rsi"] = rsi(df["close"], period=14)
#     df["sma"] = sma(df["close"], period=20)
#     df["ema"] = ema(df["close"], period=20)
#     df["volatility"] = volatility(df["close"], window=20)

#     # Input strategy
#     strategy_text = input("Enter your trading strategy in natural language (e.g., 'Buy when RSI below 30 and sell when RSI above 70'): ")

#     parser = FriendlyStrategyParser()
#     try:
#         parsed = parser.parse(strategy_text)
#     except StrategyParserError as e:
#         print(f"Error parsing strategy: {e}")
#         return

#     rules = parsed.get("rules", [])
#     if not rules:
#         print("No tradable rules parsed. Exiting.")
#         return

#     print("\nRules sent for backtesting:")
#     for rule in rules:
#         print(rule)

#     # Run dual backtest: original + adaptive
#     results_orig, results_refined = run_dual_backtest(df, rules)

#     # Summarize side-by-side
#     print("\nComparison of Original vs AI-Refined Strategy:")
#     print(f"{'Metric':<15}{'Original':>15}{'Refined':>15}")
#     print(f"{'Final Value':<15}${results_orig['final_value']:>14.2f}${results_refined['final_value']:>14.2f}")
#     print(f"{'PnL':<15}${results_orig['pnl']:>14.2f}${results_refined['pnl']:>14.2f}")
#     print(f"{'Sharpe':<15}{results_orig['sharpe']:>14.2f}{results_refined['sharpe']:>14.2f}")
#     print(f"{'Max Drawdown':<15}{results_orig['max_drawdown']*100:>13.2f}%{results_refined['max_drawdown']*100:>13.2f}%")

#     # Prompt user choice
#     choice = input("\nRefine strategy with AI Chameleon adaptation? (yes/no): ").strip().lower()
#     if choice in {"yes", "y"}:
#         print("\nRefined strategy saved as active strategy.")
#         final_results = results_refined
#     else:
#         print("\nOriginal strategy retained.")
#         final_results = results_orig

#     # Show final detailed report
#     print("\nFinal Backtest Report:\n")
#     report = generate_backtest_report(final_results)
#     print(report)

#     # Show explanation from AI Coach
#     print("\nAI Coach Explanation:")
#     explanation = generate_explanation(results_orig, results_refined)
#     print(explanation if explanation else "No significant improvements detected.")

#     # Plot equity curves side by side
#     import matplotlib.pyplot as plt
#     results_orig["equity_curve"].plot(label="Original Strategy")
#     results_refined["equity_curve"].plot(label="AI-Refined Strategy")
#     plt.title("Equity Curve Comparison")
#     plt.legend()
#     plt.show()

# if __name__ == "__main__":
#     main()















import json
import matplotlib.pyplot as plt
from data_service import fetch_data
from indicators import rsi, sma, ema, volatility
from backtester import run_backtest, check_condition , run_backtest_with_regimes
from report import generate_backtest_report
from parser import FriendlyStrategyParser, StrategyParserError
from regime_model import detect_market_regimes
from regime_adapter import adapt_strategy_for_regimes
from regime_ml_model import detect_market_regimes_ml


def print_rules(rules, title="Rules"):
    print(f"\n{title}:")
    for r in rules:
        print(f"  Action: {r['action']}, Indicator: {r['indicator']}, Condition: {r['operator']} {r['value']}")

def print_regimes(regimes):
    print("\nDetected Market Regimes:")
    regimes_count = regimes.value_counts()
    for reg, count in regimes_count.items():
        print(f"  {reg}: {count} days")

def compare_and_plot_results(results1, results2, label1="Classic", label2="AI Refined"):
    import pandas as pd

    # Print Summary Side by Side
    def fmt_res(res):
        return {
            "Final Value": f"${res['final_value']:.2f}",
            "Total PnL": f"${res['pnl']:.2f}",
            "Sharpe": f"{res['sharpe']:.2f}",
            "Max Drawdown": f"{res['max_drawdown']:.2%}",
            "Trades": len(res['trades'])
        }

    res1 = fmt_res(results1)
    res2 = fmt_res(results2)

    print(f"\n{'Metric':<15}{label1:<20}{label2:<20}")
    for k in res1.keys():
        print(f"{k:<15}{res1[k]:<20}{res2[k]:<20}")

    # Plot equity curves together
    plt.figure(figsize=(10,6))
    results1["equity_curve"].plot(label=label1)
    results2["equity_curve"].plot(label=label2)
    plt.title("Equity Curve Comparison")
    plt.xlabel("Date")
    plt.ylabel("Portfolio Value")
    plt.legend()
    plt.show()

def main():
    df = fetch_data("AAPL", "2020-01-01", "2021-01-01", "1d")
    df["rsi"] = rsi(df["close"], period=14)
    df["sma"] = sma(df["close"], period=20)
    df["ema"] = ema(df["close"], period=20)
    df["volatility"] = volatility(df["close"], window=20)

    strategy_text = input("Enter your trading strategy in natural language (e.g., 'Buy when RSI below 30 and sell when RSI above 70'): ")
    parser = FriendlyStrategyParser()
    try:
        parsed = parser.parse(strategy_text)
    except StrategyParserError as e:
        print(f"Error parsing strategy: {e}")
        return

    rules = parsed.get("rules", [])
    if not rules:
        print("No tradable rules parsed. Exiting.")
        return

    print("\nRunning Classic Backtest...")
    classic_results = run_backtest(df, rules)
    classic_report = generate_backtest_report(classic_results)
    print("\nClassic Backtest Report:\n", classic_report)

    # Show equity curve
    classic_results["equity_curve"].plot(title="Classic Strategy Equity Curve")
    plt.show()

    refined_choice = input("\nRun AI regime-adaptive refinement? (y/n): ").strip().lower()

    if refined_choice == "y":
        print("\nDetecting market regimes...")
        regimes = detect_market_regimes(df)
        print_regimes(regimes)

        print("\nAdapting strategy to market regimes...")
        regime_rules_map = adapt_strategy_for_regimes(rules, regimes)

        # Show refined strategy per regime
        for regime, r_rules in regime_rules_map.items():
            print_rules(r_rules, f"Refined Rules for Regime: {regime}")

        print("\nRunning AI Regime-Adaptive Backtest...")
        refined_results = run_backtest_with_regimes(df, regimes, regime_rules_map)
        refined_report = generate_backtest_report(refined_results)
        print("\nAI Regime-Adaptive Backtest Report:\n", refined_report)

        # Compare side by side
        compare_and_plot_results(classic_results, refined_results)

        # Ask user which strategy to save
        save_choice = input("\nWhich strategy to save? (normal/ai/none): ").strip().lower()

        if save_choice in {"normal", "ai"}:
            to_save = rules if save_choice == "normal" else [
                rule for rlist in regime_rules_map.values() for rule in rlist
            ]
            filename = input("Enter filename to save strategy (e.g. strategy.json): ").strip()
            with open(filename, "w") as f:
                json.dump(to_save, f, indent=4)
            print(f"Strategy saved to {filename}")

        else:
            print("No strategy saved.")

if __name__ == "__main__":
    main()
