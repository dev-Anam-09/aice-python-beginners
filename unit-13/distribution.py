total_cupcakes = 145
table_count = 12

cupcakes_per_table = total_cupcakes // table_count  # Floor division (//): Complete shares per table
leftover_cupcakes = total_cupcakes % table_count    
# Even/Odd Check
is_total_even = total_cupcakes % 2 == 0            
# Display Results
print(f"Total Cupcakes: {total_cupcakes}")
print(f"Total Tables: {table_count}")
print("-" * 40)
print(f"Cupcakes per table (//): {cupcakes_per_table}")
print(f"Leftover cupcakes (%):   {leftover_cupcakes}")
print(f"Is total even? (% 2):    {is_total_even} ({'Even' if is_total_even else 'Odd'})")
