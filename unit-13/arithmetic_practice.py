# Realistic dataset: Event catering budget and logistics
guest_count = 125
ticket_price = 45.00
caterer_fixed_fee = 350.00
table_capacity = 8
decor_budget = 500.00
actual_decor_spend = 312.50
gift_box_dimension = 3  # dimensions for a 3D cubic display box (3x3x3 meters)

# Arithmetic Operations
total_ticket_sales = guest_count * ticket_price          
subtotal_after_fee = total_ticket_sales - caterer_fixed_fee 
tax_added = subtotal_after_fee + 120.50                   
tables_needed = guest_count // table_capacity            
leftover_guests = guest_count % table_capacity            
display_box_volume = gift_box_dimension ** 3            
# Display Results
print(f"1. Multiplication (*):      Total Ticket Revenue  = ${total_ticket_sales:.2f}")
print(f"2. Subtraction (-):         Revenue After Fee     = ${subtotal_after_fee:.2f}")
print(f"3. Addition (+):            Total Including Tax   = ${tax_added:.2f}")
print(f"4. Division (/):            Average Cost/Guest    = ${cost_per_guest:.2f}")
print(f"5. Floor Division (//):     Full Tables Needed    = {tables_needed}")
print(f"6. Modulus (%):             Guests at Partial Table = {leftover_guests}")
print(f"7. Exponentiation (**):     Display Box Volume    = {display_box_volume} cubic meters")
