def adapt_strategy_for_regimes(rules, regimes):
    """
    Adapt input rules per regime for regime-adaptive backtesting.
    For example:
      - In 'Bear' regime, add stricter stop-losses or earlier sells.
      - In 'HighVol' regime, increase thresholds or reduce position size.
    This demo returns per-regime rule dict: {regime: [rules_for_regime]}
    """

    adapted_rules_map = {}

    for regime in ['Bull', 'Bear', 'HighVol', 'Unknown']:
        new_rules = []
        for rule in rules:
            adapted_rule = rule.copy()

            if regime == 'Bear':
                # Example: tighten sell threshold by -5% in Bear market
                if rule['action'] == 'sell' and rule['indicator'] == 'close':
                    val = rule['value']
                    if rule['operator'] == '>':
                        adapted_rule['value'] = val * 0.95
                elif rule['action'] == 'buy':
                    # More conservative: disable buys in Bear regime
                    continue

            elif regime == 'HighVol':
                # Example: only trade on strong signals
                if rule['indicator'] == 'rsi':
                    if rule['action'] == 'buy' and rule['operator'] == '<' and rule['value'] > 20:
                        adapted_rule['value'] = 20  # stricter buy threshold
                # Other regime adaptations...

            # For Bull or Unknown regime, keep rules unchanged
            if adapted_rule not in new_rules:
                new_rules.append(adapted_rule)
        adapted_rules_map[regime] = new_rules

    return adapted_rules_map
