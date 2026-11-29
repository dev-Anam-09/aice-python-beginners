import math

sales = [1250.75, 3400.00, 890.50, 4500.25, 2100.80]

total_revenue = sum(sales)
highest_sale = max(sales)
average_sale = total_revenue / len(sales)
recommended_reserve = math.ceil(total_revenue * 0.15)

print("=== QUARTERLY FINANCIAL REPORT ===")
print(f"Total Revenue:       ${total_revenue:,.2f}")
print(f"Highest Sale:        ${highest_sale:,.2f}")
print(f"Average Sale Value:  ${average_sale:,.2f}")
print(f"Emergency Reserve:   ${recommended_reserve:,.2f}")
