import matplotlib.pyplot as plt
import csv
from multi_day_simulation import run_simulation


solar_powers = list(range(400, 421))

capacities = list(range(550, 626))

target_coverage = 95

initial_energy = 50

fine_results = []


for power in solar_powers:

    for capacity in capacities:

        results = run_simulation(
            use_weather=True,
            battery_capacity=capacity,
            initial_battery_energy=initial_energy,
            maximum_solar_power=power,
            maximum_charge_power=80
        )

        coverage = results["coverage"]

        if coverage >= target_coverage:

            fine_results.append((
                power,
                capacity,
                coverage
            ))

            break


for power, capacity, coverage in fine_results:

    print(
        f"Solar: {power} W | "
        f"Battery: {capacity} Wh | "
        f"Coverage: {coverage:.4f} %"
    )

with open("fine_parameter_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Solar Power (W)",
        "Minimum Battery Capacity (Wh)",
        "Demand Coverage (%)"
    ])

    writer.writerows(fine_results)

coarse_powers = [400, 410, 450]
coarse_capacities = [625, 575, 550]

fine_powers = []
fine_capacities = []


for power, capacity, coverage in fine_results:

    fine_powers.append(power)
    fine_capacities.append(capacity)


plt.figure(figsize=(12, 7))

plt.plot(
    coarse_powers,
    coarse_capacities,
    color="red",
    marker="o",
    linestyle="--",
    linewidth=2,
    markersize=8,
    label="Coarse Pareto Front (10 W / 25 Wh)"
)

plt.plot(
    fine_powers,
    fine_capacities,
    color="blue",
    marker="o",
    linewidth=2,
    markersize=5,
    label="Fine Parameter Study (1 W / 1 Wh)"
)

plt.xlabel("Maximum Solar Power (W)")
plt.ylabel("Battery Capacity (Wh)")

plt.title("GridSense - Coarse vs. Fine Pareto Analysis")

plt.xlim(399, 421)
plt.ylim(550, 635)

plt.xticks(range(400, 421, 2))

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("pareto_comparison.png", dpi=300)

plt.show()