def get_decision(price_trend, volume, risk):

    if price_trend == "up" and volume == "high" and risk == "low":
        return "STRONG BUY"

    elif price_trend == "down" and risk == "high":
        return "STRONG SELL"

    elif price_trend == "up":
        return "BUY"

    elif price_trend == "down":
        return "SELL"

    else:
        return "HOLD"