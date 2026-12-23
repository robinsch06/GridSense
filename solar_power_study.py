import csv
import matplotlib.pyplot as plt

from multi_day_simulation import run_simulation


solar_powers = list(range(100, 501, 10))

battery_capacity = 512
initial_energy = 50


coverage_without_weather = []
coverage_with_weather = []

unused_without_weather = []
unused_with_weather = []

unmet_without_weather = []
unmet_with_weather = []

for power in solar_powers:

    results_without_weather = run_simulation(
        use_weather=False,
        battery_capacity=battery_capacity,
        initial_battery_energy=initial_energy,
        maximum_solar_power=power
    )

    results_with_weather = run_simulation(
        use_weather=True,
        battery_capacity=battery_capacity,
        initial_battery_energy=initial_energy,
        maximum_solar_power=power
    )

    coverage_without_weather.append(results_without_weather["coverage"])
    coverage_with_weather.append(results_with_weather["coverage"])

    unused_without_weather.append(results_without_weather["total_unused_energy"])
    unused_with_weather.append(results_with_weather["total_unused_energy"])

    unmet_without_weather.append(results_without_weather["total_unmet_energy"])
    unmet_with_weather.append(results_with_weather["total_unmet_energy"])

print("Number of solar powers:", len(solar_powers))
print("Results without weather:", len(coverage_without_weather))
print("Results with weather:", len(coverage_with_weather))

print("Coverage without weather:")
print(coverage_without_weather)

print("Coverage with weather:")
print(coverage_with_weather)

def find_required_power(powers, coverage_values, target):

    for i in range(len(powers)):

        if coverage_values[i] >= target:

            return powers[i]

    return None


targets = [85, 90, 95]

for target in targets:

    power_without_weather = find_required_power(
        solar_powers,
        coverage_without_weather,
        target
    )

    power_with_weather = find_required_power(
        solar_powers,
        coverage_with_weather,
        target
    )

    print(f"\nTarget coverage: {target} %")
    print("Without weather:", power_without_weather)
    print("With weather:", power_with_weather)

    if power_without_weather is not None and power_with_weather is not None:

        additional_power = power_with_weather - power_without_weather

        percentage_increase = (
            additional_power / power_without_weather * 100
        )

        print(f"Additional solar power: {additional_power} W")
        print(f"Percentage increase: {percentage_increase:.2f} %")

    else:
        print("Target not reached in both scenarios.")

with open("solar_power_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Solar Power (W)",
        "Coverage Without Weather (%)",
        "Coverage With Weather (%)",
        "Unused Energy Without Weather (Wh)",
        "Unused Energy With Weather (Wh)",
        "Unmet Energy Without Weather (Wh)",
        "Unmet Energy With Weather (Wh)"
    ])

    for row in zip(
        solar_powers,
        coverage_without_weather,
        coverage_with_weather,
        unused_without_weather,
        unused_with_weather,
        unmet_without_weather,
        unmet_with_weather,
        strict=True
    ):
        writer.writerow(row)

plt.figure(figsize=(12, 6))

plt.plot(
    solar_powers,
    coverage_without_weather,
    color="blue",
    marker="o",
    label="Without Weather Effects"
)

plt.plot(
    solar_powers,
    coverage_with_weather,
    color="green",
    marker="o",
    label="With Weather Effects"
)

plt.title("GridSense - Solar Power vs. Demand Coverage")
plt.xlabel("Maximum Solar Power (W)")
plt.ylabel("Energy Demand Covered (%)")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("solar_power_vs_coverage.png", dpi=300)

plt.figure(figsize=(12, 6))

plt.plot(
    solar_powers,
    unused_without_weather,
    color="blue",
    marker="o",
    label="Without Weather Effects"
)

plt.plot(
    solar_powers,
    unused_with_weather,
    color="green",
    marker="o",
    label="With Weather Effects"
)

plt.title("GridSense - Solar Power vs. Unused Solar Energy")
plt.xlabel("Maximum Solar Power (W)")
plt.ylabel("Unused Solar Energy (Wh)")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("solar_power_vs_unused_energy.png", dpi=300)

plt.figure(figsize=(12, 6))

plt.plot(
    solar_powers,
    unmet_without_weather,
    color="blue",
    marker="o",
    label="Without Weather Effects"
)

plt.plot(
    solar_powers,
    unmet_with_weather,
    color="green",
    marker="o",
    label="With Weather Effects"
)

plt.title("GridSense - Solar Power vs. Unmet Energy Demand")
plt.xlabel("Maximum Solar Power (W)")
plt.ylabel("Unmet Energy Demand (Wh)")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("solar_power_vs_unmet_energy.png", dpi=300)

plt.show()
