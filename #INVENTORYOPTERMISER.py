# INVENTORY OPTERMISER

from math import gcd, sqrt
inventory_data = {}
def getinteger(number, min_val=1):
    while True:
        try:
            value = int(input(number))
            if value >= min_val:
                return value
            else:
                print(f" Error Value must be at least {min_val}.")
                continue
        except ValueError:
            print("Error Invalid input, Please enter a whole number.")

def get_item_data():
    print("\n  Module 1: Inventory Data Entry ")
    item_name = input("Enter Item Name (e.g.-> Bolts, Resistors): ")


    stock_level = getinteger(" Enter Current Stock Level (Units): ")
    demand_rate = getinteger("Enter Average Daily Demand (Units/Day): ")
    inventory_data[item_name] = {
        "stock": stock_level,
        "demand": demand_rate,
        "last_updated": datetime.now().strftime("%d-%m-%Y")
    }
    print(f"Item {item_name} added to inventory.")

def calculate_prime_factors(n) :
    if n <= 1 :
        return []
    factors = []
    d = 2

    temporary_number = n
    while temporary_number % 2 == 0 :
        factors.append(2)
        temporary_number //= 2
    d = 3
    while d * d <= temporary_number:
        while temporary_number % d == 0 :
            factors.append(d)
            temporary_number //= d
        d += 2
    if temporary_number > 2:
        factors.append(temporary_number)
    factors.reverse()

    return factors

def calculate_gcd_batch_size(arr) :
    if not arr :
        return 0
    result = arr[0]
    for i in range(1, len(arr)):
        result = gcd(result, arr[i])
    return result
def find_fibonacci(number) :
    if number <= 0:
        return 0
    if number == 1:
        return 1

    a, b = 0, 1
    for i in range(2, number + 1) :
        a, b = b, a + b
    return b

def analyze_inventory()  :
    print("\n    Module 3: Optimization. Analysis and Report    ")
    if not inventory_data:
        print("Inventory is empty. Add items first.")
        return
    total_items = len(inventory_data)
    total_stock_sum = 0
    all_demand_rates = []

    print("\n Items Specific Analysis:")
    print("-" * 50)
    for item_name,  data in inventory_data.items() :
        stock = data['stock']
        demand = data['demand']
        all_demand_rates.append(demand)

        total_stock_sum += stock
        days_left = stock / demand if   demand > 0 \
            else "zero demand"

        stock_prime_factors = calculate_prime_factors(stock)

        print(f"Item name : {item_name}")
        print(f"  Stock available  {stock} units in  Demands {demand} units/day")
        print(f"  Days remaining  {days_left:.2f}" if isinstance(days_left, float) else f"  Days remaining  {days_left}")
        print(f"  Stock Prime Factors {stock_prime_factors} (Largest Factor {stock_prime_factors[0] if stock_prime_factors else 'N/A'})")
        print("-" * 50)

    print("\n  Optimization Report:  ")
    print(f"Total  Items Tracked {total_items}")
    print(f"Total remaining Stock {total_stock_sum}")
    common_batch_size = calculate_gcd_batch_size(all_demand_rates)
    print(f"Recommended Order Batch Size (GCD of all Demands) {common_batch_size}")
    fibonacci_projection_days = common_batch_size if common_batch_size <= 25 else 25
    forecast_multiplier = find_fibonacci(fibonacci_projection_days)

    print(f"Demand Forecast Multiplier (Fibonacci({fibonacci_projection_days})) {forecast_multiplier}")
    print(f"Potential Total Reorder Quantity (Multiplier * Global Batch) {forecast_multiplier * common_batch_size}")
def main():
    print("=" * 65)
    print("INVENTORY OPTIMIZATION AND BATCH SIZING TOOL")
    print("=" * 65)
    while True:
        print("\nMain Menu:")
        print("1. Add New Item Data")
        print("2. Analyze Inventory & Run Optimization Report")
        print("3. Exiting Program")
        choice = input("Enter choice (1-3): ")
        if choice == '1':
            get_item_data()
        elif choice == '2':
            analyze_inventory()
        elif choice == '3':
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")
if __name__ == "__main__":
    from datetime import datetime
    main()