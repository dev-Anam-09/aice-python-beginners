amount_usd = float(input("Enter amount in USD: "))

usd_to_Ngn = 1345.92
usd_to_jpy = 155.40

amount_eur = amount_usd * usd_to_Ngn
amount_jpy = amount_usd * usd_to_jpy

print(f"USD: ${amount_usd:,.2f}")
print(f"EUR: €{amount_Ngn:,.2f}")
print(f"JPY: ¥{amount_jpy:,.2f}")
