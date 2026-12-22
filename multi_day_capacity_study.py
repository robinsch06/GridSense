import matplotlib.pyplot as plt
import csv
from multi_day_simulation import run_simulation


capacities = list(range(100, 1001, 25))

initial_energy = 50

coverage_without_weather = []
coverage_with_weather = []

unused_without_weather = []
unused_with_weather = []

unmet_without_weather = []
unmet_with_weather = []

for capacity in capacities:

    results_without_weather = run_simulation(
        use_weather=False,
        battery_capacity=capacity,
        initial_battery_energy=initial_energy
    )

    results_with_weather = run_simulation(
        use_weather=True,
        battery_capacity=capacity,
        initial_battery_energy=initial_energy
    )

    coverage_without_weather.append(results_without_weather["coverage"])
    coverage_with_weather.append(results_with_weather["coverage"])

    unused_without_weather.append(results_without_weather["total_unused_energy"])
    unused_with_weather.append(results_with_weather["total_unused_energy"])

    unmet_without_weather.append(results_without_weather["total_unmet_energy"])
    unmet_with_weather.append(results_with_weather["total_unmet_energy"])
    

print("Number of capacities:", len(capacities))
print("Results without weather:", len(coverage_without_weather))
print("Results with weather:", len(coverage_with_weather))

print("Coverage without weather:")
print(coverage_without_weather)

print("Coverage with weather:")
print(coverage_with_weather)

max_coverage_without_weather = max(coverage_without_weather)
max_coverage_with_weather = max(coverage_with_weather)

index_without_weather = coverage_without_weather.index(
    max_coverage_without_weather
)

index_with_weather = coverage_with_weather.index(
    max_coverage_with_weather
)

plateau_without_weather = capacities[index_without_weather]
plateau_with_weather = capacities[index_with_weather]

print("GridSense - Battery Capacity Analysis")
print("------------------------------------")

print("Without Weather Effects")
print(f"Maximum coverage: {max_coverage_without_weather:.2f} %")
print(f"Plateau capacity: {plateau_without_weather} Wh")

print()

print("With Weather Effects")
print(f"Maximum coverage: {max_coverage_with_weather:.2f} %")
print(f"Plateau capacity: {plateau_with_weather} Wh")

with open("multi_day_capacity_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Battery Capacity (Wh)",
        "Coverage Without Weather (%)",
        "Coverage With Weather (%)",
        "Unused Energy Without Weather (Wh)",
        "Unused Energy With Weather (Wh)",
        "Unmet Energy Without Weather (Wh)",
        "Unmet Energy With Weather (Wh)"
    ])

    for row in zip(
        capacities,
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
    capacities,
    coverage_without_weather,
    color="blue",
    marker="o",
    label="Without Weather Effects"
)

plt.plot(
    capacities,
    coverage_with_weather,
    color="green",
    marker="o",
    label="With Weather Effects"
)

plt.title("GridSense - Battery Capacity vs. Demand Coverage")
plt.xlabel("Battery Capacity (Wh)")
plt.ylabel("Energy Demand Covered (%)")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("capacity_vs_coverage.png", dpi=300)

plt.figure(figsize=(12, 6))

plt.plot(
    capacities,
    unused_without_weather,
    color="blue",
    marker="o",
    label="Without Weather Effects"
)

plt.plot(
    capacities,
    unused_with_weather,
    color="green",
    marker="o",
    label="With Weather Effects"
)

plt.title("GridSense - Battery Capacity vs. Unused Solar Energy")
plt.xlabel("Battery Capacity (Wh)")
plt.ylabel("Unused Solar Energy (Wh)")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("capacity_vs_unused_energy.png", dpi=300)

plt.figure(figsize=(12, 6))

plt.plot(
    capacities,
    unmet_without_weather,
    color="blue",
    marker="o",
    label="Without Weather Effects"
)

plt.plot(
    capacities,
    unmet_with_weather,
    color="green",
    marker="o",
    label="With Weather Effects"
)

plt.title("GridSense - Battery Capacity vs. Unmet Energy Demand")
plt.xlabel("Battery Capacity (Wh)")
plt.ylabel("Unmet Energy Demand (Wh)")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("capacity_vs_unmet_energy.png", dpi=300)
plt.show()