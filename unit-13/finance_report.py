# Math functions and a formatted report

import math

sales = [125000, 87500, 240000, 96500, 150000]
expenses = 475000.678
plot_area = 144

total_sales = sum(sales)
highest_sale = max(sales)
lowest_sale = min(sales)
average_sale = total_sales / len(sales)
rounded_expenses = round(expenses, 2)
side_of_plot = math.sqrt(plot_area)

print("=== Finance Report ===")
print(f"Total sales: {total_sales:,}")
print(f"Highest sale: {highest_sale:,}")
print(f"Lowest sale: {lowest_sale:,}")
print(f"Average sale: {average_sale:,.2f}")
print(f"Rounded expenses: {rounded_expenses:,.2f}")
print(f"Square root of {plot_area}: {side_of_plot}")
print(f"Profit: {total_sales - rounded_expenses:,.2f}")
