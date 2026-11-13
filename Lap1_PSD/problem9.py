def electricity_bill(kwh):
    if kwh < 0:
        return None

    tier1 = min(max(kwh, 0), 50)
    tier2 = min(max(kwh - 50, 0), 150)
    tier3 = max(kwh - 200, 0)
  
    energy_cost = (tier1 * 480) + (tier2 * 610) + (tier3 * 730)

    subtotal = energy_cost + 2000
    total_bill = subtotal * 1.1

    return round(total_bill)

test_values = [0, 35, 50, 120, 200, 350]
exchange_rate = 4100

for kwh in test_values:
    bill = electricity_bill(kwh)
    usd = bill / exchange_rate
    print(f"{kwh:3d} kWh -> {bill:9,d} riel (= {usd:5.2f} USD)")

print("\n" + "=" * 40 + "\n")

try:
    user_input = float(input("Enter your monthly consumption (kWh): "))
    user_bill = electricity_bill(user_input)

    if user_bill is None:
        print("Invalid input: Consumption cannot be negative.")
    else:
        user_usd = user_bill / exchange_rate
    print(f"{user_input} kWh -> {user_bill:9,d} riel (= {user_usd:5.2f} USD)")
except ValueError:
    print("Please enter a valid numeric value.")