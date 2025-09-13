import pandas as pd
import numpy as np

def check_condition(value, operator, threshold):
    """Evaluate rule condition safely."""
    if pd.isna(value):
        return False
    if operator == "<":
        return value < threshold
    elif operator == ">":
        return value > threshold
    elif operator == "<=":
        return value <= threshold
    elif operator == ">=":
        return value >= threshold
    return False


def run_backtest(df, rules, initial_cash=10000):
    """
    Rule-based backtest engine.

    Parameters
    ----------
    df : DataFrame with ['close'] and indicator columns
    rules : list of dicts
        Example:
        [
          {"indicator":"rsi","operator":"<","value":30,"action":"buy"},
          {"indicator":"rsi","operator":">","value":70,"action":"sell"}
        ]
    initial_cash : float

    Returns
    -------
    dict with trades, equity_curve, metrics
    """
    cash = initial_cash
    position = 0
    trades = []
    equity_curve = []

    for date, row in df.iterrows():
        price = row["close"]

        for rule in rules:
            ind_val = row.get(rule["indicator"], None)
            if ind_val is None:
                continue

            if check_condition(ind_val, rule["operator"], rule["value"]):
                if rule["action"] == "buy" and cash >= price:
                    cash -= price
                    position += 1
                    trades.append({"date": str(date), "action": "buy", "price": price, "size": 1})
                elif rule["action"] == "sell" and position > 0:
                    cash += price
                    position -= 1
                    trades.append({"date": str(date), "action": "sell", "price": price, "size": 1})

        portfolio_value = cash + position * price
        equity_curve.append(portfolio_value)

    equity_curve = pd.Series(equity_curve, index=df.index)

    # ---- Metrics ----
    pnl = equity_curve.iloc[-1] - initial_cash
    returns = equity_curve.pct_change().dropna()
    sharpe = (returns.mean() / returns.std()) * np.sqrt(252) if not returns.empty else 0
    running_max = equity_curve.cummax()
    drawdowns = (equity_curve - running_max) / running_max
    max_drawdown = drawdowns.min()

    return {
        "trades": trades,
        "equity_curve": equity_curve,
        "final_value": equity_curve.iloc[-1],
        "pnl": pnl,
        "sharpe": sharpe,
        "max_drawdown": max_drawdown
    }



def run_backtest_with_regimes(df, regimes, regime_rules_map, initial_cash=10000):
    """
    Run backtest applying different rules depending on daily regime.
    """
    cash = initial_cash
    position = 0
    trades = []
    equity_curve = []

    for date, row in df.iterrows():
        price = row['close']
        regime = regimes.get(date, 'Unknown')
        rules = regime_rules_map.get(regime, [])

        for rule in rules:
            ind_val = row.get(rule['indicator'], None)
            if ind_val is None:
                continue
            if check_condition(ind_val, rule['operator'], rule['value']):
                if rule['action'] == 'buy' and cash >= price:
                    cash -= price
                    position += 1
                    trades.append({'date': str(date), 'action': 'buy', 'price': price, 'size': 1, 'regime': regime})
                elif rule['action'] == 'sell' and position > 0:
                    cash += price
                    position -= 1
                    trades.append({'date': str(date), 'action': 'sell', 'price': price, 'size': 1, 'regime': regime})

        portfolio_value = cash + position * price
        equity_curve.append(portfolio_value)

    equity_curve = pd.Series(equity_curve, index=df.index)
    pnl = equity_curve.iloc[-1] - initial_cash
    returns = equity_curve.pct_change().dropna()
    sharpe = (returns.mean() / returns.std()) * (252 ** 0.5) if not returns.empty else 0
    running_max = equity_curve.cummax()
    drawdowns = (equity_curve - running_max) / running_max
    max_drawdown = drawdowns.min()

    return {
        'trades': trades,
        'equity_curve': equity_curve,
        'final_value': equity_curve.iloc[-1],
        'pnl': pnl,
        'sharpe': sharpe,
        'max_drawdown': max_drawdown
    }
