# import re
# from typing import List, Dict, Union

# class StrategyParserError(Exception):
#     pass

# class FriendlyStrategyParser:
#     """
#     Natural-language-to-json strategy parser for non-traders.

#     Supports vague terms and risk level inputs.

#     Usage:
#         parser = FriendlyStrategyParser()
#         rules = parser.parse("Sell stocks when Apple price goes high and keep medium risk")
#     """

#     # Known indicators and aliases
#     INDICATOR_ALIASES = {
#         "price": "close",  # unify price to 'close' column
#         "close price": "close",
#         "rsi": "rsi",
#         "relative strength index": "rsi",
#         "sma": "sma",
#         "simple moving average": "sma",
#         "ema": "ema",
#         "exponential moving average": "ema",
#         "volatility": "volatility",
#         "volume": "volume",
#         "apple price": "close",  # special case for Apple
#         "aapl price": "close",
#     }

#     # Operators for vague terms
#     VAGUE_OPERATORS = {
#         "goes high": ">",
#         "goes above": ">",
#         "goes over": ">",
#         "high": ">",
#         "above": ">",
#         "over": ">",
#         "goes low": "<",
#         "goes below": "<",
#         "low": "<",
#         "below": "<",
#         "under": "<",
#         "drops": "<",
#         "falls": "<",
#         "rises": ">",  # For upward movement, treated as >
#     }

#     # Risk profiles mapped to concrete numeric thresholds/factors
#     # For example 'medium risk' means max drawdown ~15%, 'low risk' ~5%, 'high risk' ~25%
#     RISK_PROFILE_MAPPING = {
#         "low": {"max_drawdown": 0.05, "stop_loss_pct": 0.03},
#         "medium": {"max_drawdown": 0.15, "stop_loss_pct": 0.1},
#         "high": {"max_drawdown": 0.25, "stop_loss_pct": 0.2},
#     }

#     ACTIONS = {"buy", "sell"}

#     def __init__(self):
#         # Default fallback thresholds for vague expressions if no value specified
#         self.default_thresholds = {
#             "close": {"high": 1.05, "low": 0.95}, # 5% up/down moves as threshold fallback
#         }

#     def _normalize_indicator(self, text: str) -> Union[str, None]:
#         key = text.strip().lower()
#         return self.INDICATOR_ALIASES.get(key, None)

#     def _normalize_operator(self, text: str) -> Union[str, None]:
#         if not text:
#             return None
#         key = text.strip().lower()
#         # Direct symbol?
#         if key in {">", "<", ">=", "<=", "==", "="}:
#             return key if key != "=" else "=="
#         # Look for vague operator
#         for phrase, op in self.VAGUE_OPERATORS.items():
#             if phrase in key:
#                 return op
#         # Try exact match
#         return self.VAGUE_OPERATORS.get(key, None)

#     def _extract_action(self, text: str) -> Union[str, None]:
#         for act in self.ACTIONS:
#             if act in text.lower():
#                 return act
#         return None

#     def _extract_risk_profile(self, text: str) -> Union[Dict[str, float], None]:
#         for level in self.RISK_PROFILE_MAPPING.keys():
#             if level in text.lower():
#                 return self.RISK_PROFILE_MAPPING[level]
#         return None

#     def parse(self, text: str) -> Dict[str, Union[List[Dict], Dict]]:
#         """
#         Parses friendly natural language text to structured rules + risk profile.

#         Returns dict:
#           {
#             "rules": [
#                {"indicator":"close","operator":">","value":..., "action":"sell"},
#                ...
#             ],
#             "risk_profile": {"max_drawdown":..., "stop_loss_pct":...} or None
#           }
#         """
#         if not text or not text.strip():
#             raise StrategyParserError("Input text is empty.")

#         text = text.lower()

#         rules = []
#         risk_profile = self._extract_risk_profile(text)

#         # Try to parse sentences for rule patterns using relaxed heuristics
#         # Example inputs:
#         # "sell stocks when apple price goes high"
#         # "buy when rsi below 30"
#         # "sell if close price drops below 100"
#         # "medium risk with low drawdown"

#         # Divide by ',' or 'and' to get candidate rule phrases
#         parts = re.split(r'\band\b|,', text)

#         for part in parts:
#             # Try find action first
#             action = self._extract_action(part)
#             if not action:
#                 continue  # skip parts with no action
            
#             # Identify indicator mention
#             indicator = None
#             value = None
#             operator = None

#             # Extract indicator by searching known indicators in part
#             for ind_text in self.INDICATOR_ALIASES.keys():
#                 if ind_text in part:
#                     indicator = self._normalize_indicator(ind_text)
#                     break
            
#             # If no explicit indicator found, assign 'close' as fallback if 'price' or 'apple price' mentioned
#             if not indicator and ("price" in part or "apple" in part or "aapl" in part):
#                 indicator = "close"

#             # Extract operator from vague terms or symbols
#             # Search for all operator phrases we support in the part
#             for phrase in sorted(self.VAGUE_OPERATORS.keys(), key=len, reverse=True):
#                 if phrase in part:
#                     operator = self._normalize_operator(phrase)
#                     break
            
#             # Extract numeric value if present
#             num_match = re.search(r'[-]?\d+(\.\d+)?', part)
#             if num_match:
#                 value = float(num_match.group(0))

#             # If operator missing but vague terms "goes high"/"goes low" present without number,
#             # set default threshold based on price or indicator
#             if operator and value is None:
#                 if indicator == "close":
#                     # Use default relative threshold (e.g. >1.05 or <0.95 means 5% increase/decrease)
#                     if operator == ">":
#                         value = self.default_thresholds["close"]["high"]
#                     elif operator == "<":
#                         value = self.default_thresholds["close"]["low"]

#             # If still missing essential parts, skip
#             if indicator is None or operator is None or value is None:
#                 # If vague "price goes high" without numbers → create generic rules
#                 # For very vague inputs like "sell stocks when apple price goes high"
#                 if indicator == "close" and operator is not None and value is None:
#                     # Use default thresholds as fallback values
#                     fallback_value = (self.default_thresholds["close"]["high"] if operator == ">" else self.default_thresholds["close"]["low"])
#                     value = fallback_value

#                 else:
#                     # Cannot parse rule in this part; skip
#                     continue

#             # Fix value if it looks like relative percentage: e.g. >1.05 means 5% increase or <0.95 means 5% drop
#             # For price based indicators, interpret >1.05 as relative multiplier (e.g. price > 105% of some baseline)
#             # However, since backtester expects absolute values, we keep as-is; user must understand.
            
#             rule = {
#                 "indicator": indicator,
#                 "operator": operator,
#                 "value": value,
#                 "action": action
#             }
#             rules.append(rule)

#         if not rules:
#             raise StrategyParserError("No actionable rules could be parsed from input.")

#         return {
#             "rules": rules,
#             "risk_profile": risk_profile
#         }


# # Demo usage
# if __name__ == "__main__":
#     parser = FriendlyStrategyParser()

#     examples = [
#         "Sell stocks when apple price goes high or low",
#         "Buy when RSI below 30 and sell when RSI above 70",
#         "Give me medium risk strategy where loss is not too much",
#         "Sell if price goes above 150",
#         "Buy when volume is high",
#         "Sell when volatility goes high",
#         "Buy if AAPL price falls below 100",
#         "I want a low risk strategy",
#         "sell when apple price is low",
#     ]

#     for ex in examples:
#         print(f"\nInput: {ex}")
#         try:
#             output = parser.parse(ex)
#             print("Parsed Rules and Risk Profile:")
#             print(output)
#         except StrategyParserError as e:
#             print(f"Error: {str(e)}")



































import re
from typing import List, Dict, Union

class StrategyParserError(Exception):
    pass

class FriendlyStrategyParser:
    INDICATOR_ALIASES = {
        "price": "close",
        "close price": "close",
        "rsi": "rsi",
        "relative strength index": "rsi",
        "sma": "sma",
        "simple moving average": "sma",
        "ema": "ema",
        "exponential moving average": "ema",
        "volatility": "volatility",
        "volume": "volume",
        "apple price": "close",
        "aapl price": "close",
    }

    VAGUE_OPERATORS = {
        "goes high": ">",
        "goes above": ">",
        "goes over": ">",
        "high": ">",
        "above": ">",
        "over": ">",
        "goes low": "<",
        "goes below": "<",
        "low": "<",
        "below": "<",
        "under": "<",
        "drops": "<",
        "falls": "<",
        "rises": ">", 
    }

    ACTIONS = {"buy", "sell"}

    def __init__(self):
        self.default_thresholds = {
            "close": {"high": 1.05, "low": 0.95},
        }

    def _normalize_indicator(self, text: str) -> Union[str, None]:
        key = text.strip().lower()
        return self.INDICATOR_ALIASES.get(key, None)

    def _normalize_operator(self, text: str) -> Union[str, None]:
        if not text:
            return None
        key = text.strip().lower()
        if key in {">", "<", ">=", "<=", "==", "="}:
            return key if key != "=" else "=="
        for phrase, op in self.VAGUE_OPERATORS.items():
            if phrase in key:
                return op
        return None

    def _extract_action(self, text: str) -> Union[str, None]:
        for act in self.ACTIONS:
            if act in text.lower():
                return act
        return None

    def parse(self, text: str) -> Dict[str, Union[List[Dict], Dict]]:
        if not text or not text.strip():
            raise StrategyParserError("Input text is empty.")
        text = text.lower()
        rules = []

        parts = re.split(r'\band\b|,', text)

        for part in parts:
            action = self._extract_action(part)
            if not action:
                continue

            indicator = None
            operator = None
            value = None

            for ind_text in self.INDICATOR_ALIASES.keys():
                if ind_text in part:
                    indicator = self._normalize_indicator(ind_text)
                    break

            if not indicator and ("price" in part or "apple" in part or "aapl" in part):
                indicator = "close"

            # Check for relative percentage move phrase: "goes up/down by X%"
            pct_move_match = re.search(r'(goes (up|down) by|drops|falls) (\d+(\.\d+)?)\s*%', part)
            if pct_move_match and indicator == "close":
                direction = pct_move_match.group(2) or ("down" if "down" in pct_move_match.group(1) or "drops" in pct_move_match.group(1) or "falls" in pct_move_match.group(1) else "up")
                pct = float(pct_move_match.group(3))
                if direction == "down":
                    operator = "<"
                    value = 1 - pct / 100.0  # e.g. 5% down is 0.95
                else:
                    operator = ">"
                    value = 1 + pct / 100.0  # e.g. 5% up is 1.05
            else:
                for phrase in sorted(self.VAGUE_OPERATORS.keys(), key=len, reverse=True):
                    if phrase in part:
                        operator = self._normalize_operator(phrase)
                        break

                num_match = re.search(r'[-]?\d+(\.\d+)?', part)
                if num_match:
                    value = float(num_match.group(0))

                if operator and value is None:
                    if indicator == "close":
                        if operator == ">":
                            value = self.default_thresholds["close"]["high"]
                        elif operator == "<":
                            value = self.default_thresholds["close"]["low"]

            if indicator is None or operator is None or value is None:
                continue

            rule = {
                "indicator": indicator,
                "operator": operator,
                "value": value,
                "action": action,
            }

            rules.append(rule)

        if not rules:
            raise StrategyParserError("No actionable rules could be parsed from input.")

        return {"rules": rules, "risk_profile": None}

# Example Demonstration
if __name__ == "__main__":
    parser = FriendlyStrategyParser()
    examples = [
        "buy when apple price goes down by 5%",
        "sell when aapl price rises by 3%",
        "buy when RSI below 30 and sell when RSI above 70",
    ]
    for text in examples:
        print(f"\nInput: {text}")
        try:
            output = parser.parse(text)
            print("Parsed Rules and Risk Profile:")
            print(output)
        except StrategyParserError as e:
            print(f"Error: {str(e)}")
