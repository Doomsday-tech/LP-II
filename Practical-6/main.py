from rules import get_decision

print("=== Stock Market Expert System ===")

price_trend = input("Enter price trend (up/down/stable): ").lower()
volume = input("Enter volume (high/low): ").lower()

decision = get_decision(price_trend, volume)

print(f"\nExpert Decision: {decision}")