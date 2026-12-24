import csv
from multi_day_simulation import run_simulation


configurations = [
    (300, 512),
    (340, 800)
]

charge_powers = [40, 60, 80, 120, 160]

initial_energy = 50
charge_results = []

for solar_power, battery_capacity in configurations:

    print(f"\nSolar power: {solar_power} W")
    print(f"Battery capacity: {battery_capacity} Wh")
    print("-" * 40)

    for charge_power in charge_powers:

        results = run_simulation(
            use_weather=True,
            battery_capacity=battery_capacity,
            initial_battery_energy=initial_energy,
            maximum_solar_power=solar_power,
            maximum_charge_power=charge_power
        )

        coverage = results["coverage"]

        charge_results.append((
            solar_power,
            battery_capacity,
            charge_power,
            coverage
        ))

        print(
            f"Charge power: {charge_power} W | "
            f"Coverage: {coverage:.2f} %"
        )
        
with open("charge_power_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Solar Power (W)",
        "Battery Capacity (Wh)",
        "Maximum Charge Power (W)",
        "Demand Coverage (%)"
    ])

    writer.writerows(charge_results)