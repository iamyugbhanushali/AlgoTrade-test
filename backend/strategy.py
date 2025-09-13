# # strategy_chameleon.py

# import pandas as pd
# import numpy as np
# from backtester import run_backtest, check_condition

# def label_market_regimes(df, window=30, ret_threshold=0.05, vol_threshold=0.02):
#     """
#     Add a 'regime' column to df labeling market regimes according to heuristics.
#     """
#     df = df.copy()
#     df["return_30d"] = df["close"].pct_change(periods=window)
#     df["volatility_30d"] = df["close"].rolling(window=window).std() / df["close"].rolling(window=window).mean()
#     df["regime"] = "Sideways Chop"
#     df.loc[df["return_30d"] > ret_threshold, "regime"] = "Bull Trend"
#     df.loc[df["return_30d"] < -ret_threshold, "regime"] = "Bear Trend"
#     df.loc[df["volatility_30d"] > vol_threshold, "regime"] = "High Volatility"
#     return df

# def adapt_strategy_for_regime(rules, regime):
#     """
#     Modify the original rules dynamically depending on market regime.
#     """
#     adapted_rules = []
#     for rule in rules:
#         new_rule = rule.copy()
#         if regime == "Bull Trend":
#             # Example: widen target thresholds by 10%
#             if new_rule["operator"] in {">", ">="}:
#                 new_rule["value"] *= 1.1
#             elif new_rule["operator"] in {"<", "<="}:
#                 new_rule["value"] *= 0.9
#             # Could add bigger position size logic in backtester if needed
#         elif regime == "Bear Trend":
#             # Flip buy/sell actions and tighten stops by 10%
#             if new_rule["action"] == "buy":
#                 new_rule["action"] = "sell"
#             elif new_rule["action"] == "sell":
#                 new_rule["action"] = "buy"
#             if new_rule["operator"] in {">", ">="}:
#                 new_rule["value"] *= 0.9
#             elif new_rule["operator"] in {"<", "<="}:
#                 new_rule["value"] *= 1.1
#         elif regime == "High Volatility":
#             # Widen stops by 20%
#             if new_rule["operator"] in {">", ">="}:
#                 new_rule["value"] *= 1.2
#             elif new_rule["operator"] in {"<", "<="}:
#                 new_rule["value"] *= 0.8
#             # Position size reduction handled in backtester optionally
#         elif regime == "Sideways Chop":
#             # No change or custom logic for sideways market
#             pass
#         adapted_rules.append(new_rule)
#     return adapted_rules

# def run_dual_backtest(df, base_rules):
#     """Run backtest on both original and AI-adapted strategies."""
    
#     # Label regimes first
#     df = label_market_regimes(df)
    
#     # Original Strategy Result
#     results_original = run_backtest(df, base_rules)
    
#     # Adaptive Strategy Result
#     cash = 10000
#     position = 0
#     trades = []
#     equity_curve = []
    
#     for date, row in df.iterrows():
#         regime = row.get("regime", "Sideways Chop")
#         adapted_rules = adapt_strategy_for_regime(base_rules, regime)
#         price = row["close"]
        
#         for rule in adapted_rules:
#             ind_val = row.get(rule["indicator"], None)
#             if ind_val is None:
#                 continue
#             if check_condition(ind_val, rule["operator"], rule["value"]):
#                 if rule["action"] == "buy" and cash >= price:
#                     cash -= price
#                     position += 1
#                     trades.append({"date": str(date), "action": "buy", "price": price, "size": 1})
#                 elif rule["action"] == "sell" and position > 0:
#                     cash += price
#                     position -= 1
#                     trades.append({"date": str(date), "action": "sell", "price": price, "size": 1})
#         portfolio_value = cash + position * price
#         equity_curve.append(portfolio_value)
    
#     equity_curve = pd.Series(equity_curve, index=df.index)
#     pnl = equity_curve.iloc[-1] - 10000
#     returns = equity_curve.pct_change().dropna()
#     sharpe = (returns.mean() / returns.std()) * np.sqrt(252) if not returns.empty else 0
#     running_max = equity_curve.cummax()
#     drawdowns = (equity_curve - running_max) / running_max
#     max_drawdown = drawdowns.min()
    
#     results_adapted = {
#         "trades": trades,
#         "equity_curve": equity_curve,
#         "final_value": equity_curve.iloc[-1],
#         "pnl": pnl,
#         "sharpe": sharpe,
#         "max_drawdown": max_drawdown
#     }
    
#     return df['regime'],results_original, results_adapted

# def generate_explanation(results_orig, results_refined):
#     explanations = []
#     if abs(results_refined['max_drawdown']) < abs(results_orig['max_drawdown']):
#         explanations.append("Drawdown reduced by applying tighter stop-loss or flipping signals during Bear regimes.")
#     if results_refined['sharpe'] > results_orig['sharpe']:
#         explanations.append("Sharpe ratio improved by dynamically scaling positions during volatile regimes.")
#     return "\n".join(explanations)































