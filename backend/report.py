from datetime import datetime

def format_date(date_str):
    try:
        return datetime.strptime(date_str.split(" ")[0], "%Y-%m-%d").strftime("%b %d, %Y")
    except Exception:
        return date_str

def generate_backtest_report(results):
    report = []

    # Overall performance
    report.append(f"Final portfolio value: ${results['final_value']:.2f}")
    report.append(f"Total P&L: ${results['pnl']:.2f}")

    # Sharpe ratio interpretation
    sharpe = results.get('sharpe', None)
    if sharpe is not None:
        if sharpe > 1:
            report.append(f"Sharpe Ratio: {sharpe:.2f} (Strong risk-adjusted returns)")
        elif sharpe > 0.5:
            report.append(f"Sharpe Ratio: {sharpe:.2f} (Moderate risk-adjusted returns)")
        else:
            report.append(f"Sharpe Ratio: {sharpe:.2f} (Weak risk-adjusted returns)")

    # Max drawdown interpretation
    max_dd = results.get('max_drawdown', None)
    if max_dd is not None:
        dd_pct = abs(max_dd) * 100
        report.append(f"Max Drawdown: {dd_pct:.2f}%")
        if dd_pct > 30:
            report.append("Warning: High drawdown observed — significant risk of large losses.")
        elif dd_pct > 10:
            report.append("Moderate drawdown detected — consider improving risk controls.")
        else:
            report.append("Drawdown is within acceptable limits.")

    # Trades summary
    trades = results.get('trades', [])
    if trades:
        buys = len([t for t in trades if t['action'] == 'buy'])
        sells = len([t for t in trades if t['action'] == 'sell'])
        report.append(f"Strategy executed {len(trades)} trades: {buys} buys and {sells} sells.")
        # Show some trades if few
        if len(trades) <= 10:
            report.append("Trade details:")
            for trade in trades:
                d = format_date(trade['date'])
                action = trade['action'].capitalize()
                price = trade['price']
                size = trade['size']
                report.append(f" - {d}: {action} {size} unit(s) at ${price:.2f}")
    else:
        report.append("No trades were executed during the backtest period.")

    return '\n'.join(report)
