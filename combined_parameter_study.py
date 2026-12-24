import csv
import matplotlib.pyplot as plt
from multi_day_simulation import run_simulation
from pareto_analysis import find_pareto_systems

solar_powers = list(range(100, 501, 10))

capacities = list(range(100, 1101, 25))

initial_energy = 50

def calculate_coverage_matrix(use_weather):

    matrix = []

    for power in solar_powers:

        row = []

        for capacity in capacities:

            results = run_simulation(
                use_weather=use_weather,
                battery_capacity=capacity,
                initial_battery_energy=initial_energy,
                maximum_solar_power=power
            )

            row.append(results["coverage"])

        matrix.append(row)

    return matrix


coverage_matrix = calculate_coverage_matrix(
    use_weather=True
)

coverage_without_weather = calculate_coverage_matrix(
    use_weather=False
)

print("Number of solar powers:", len(solar_powers))
print("Number of battery capacities:", len(capacities))

print("Total parameter study simulations:",
      len(solar_powers) * len(capacities) * 2)


i = solar_powers.index(120)
j = capacities.index(500)

print(f"With weather: {coverage_matrix[i][j]:.2f} %")

print(f"Without weather: {coverage_without_weather[i][j]:.2f} %")

target_coverage = 95

valid_systems = []


for i in range(len(solar_powers)):

    for j in range(len(capacities)):

        coverage = coverage_matrix[i][j]

        if coverage >= target_coverage:

            valid_systems.append((
                solar_powers[i],
                capacities[j],
                coverage
            ))


print("\nPareto Analysis")

print("Target coverage:", target_coverage, "%")

print("Number of valid systems:", len(valid_systems))

pareto_systems = find_pareto_systems(valid_systems)


print("\nPareto-optimal systems:")

print("Number of Pareto-optimal systems:", len(pareto_systems))


for power, capacity, coverage in pareto_systems:

    print(
        f"Solar: {power} W | "
        f"Battery: {capacity} Wh | "
        f"Coverage: {coverage:.2f} %"
    )

with open("combined_parameter_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Solar Power (W)",
        "Battery Capacity (Wh)",
        "Coverage Without Weather (%)",
        "Coverage With Weather (%)",
        "Meets 95% Target With Weather",
        "Pareto Optimal With Weather"
    ])

    for i in range(len(solar_powers)):

        for j in range(len(capacities)):

            power = solar_powers[i]
            capacity = capacities[j]

            coverage = coverage_matrix[i][j]

            system = (power, capacity, coverage)

            writer.writerow([
                power,
                capacity,
                coverage_without_weather[i][j],
                coverage,
                coverage >= target_coverage,
                system in pareto_systems
            ])

plateau_capacities = []

for i in range(len(solar_powers)):

    row = coverage_matrix[i]

    maximum_coverage = max(row)

    index = row.index(maximum_coverage)

    plateau_capacity = capacities[index]

    plateau_capacities.append(plateau_capacity)

    print(
        f"Solar: {solar_powers[i]} W | "
        f"Max coverage: {maximum_coverage:.2f} % | "
        f"First maximum: {plateau_capacity} Wh"
    )


plt.figure(figsize=(12, 8))

plt.imshow(
    coverage_matrix,
    cmap="viridis",
    origin="lower",
    aspect="auto",
    interpolation="nearest",
    vmin=0,
    vmax=100
)

plt.colorbar(label="Energy Demand Covered (%)")

plt.xticks(
    range(0, len(capacities), 4),
    capacities[::4]
)

plt.yticks(
    range(0, len(solar_powers), 5),
    solar_powers[::5]
)

contours = plt.contour(
    coverage_matrix,
    levels=[85, 90, 95],
    colors="black",
    linewidths=1.5
)

plt.clabel(
    contours,
    inline=True,
    fontsize=10,
    fmt="%d%%"
)

plateau_positions = []

for capacity in plateau_capacities:

    if capacity == capacities[-1]:
        plateau_positions.append(None)

    else:
        plateau_positions.append(
            capacities.index(capacity)
        )


plt.plot(
    plateau_positions,
    range(len(solar_powers)),
    color="navy",
    linestyle="--",
    linewidth=2.5,
    label="Battery Capacity Plateau"
)

plt.legend(loc="upper left")

plt.xlabel("Battery Capacity (Wh)")
plt.ylabel("Maximum Solar Power (W)")

plt.title(
    "GridSense - Combined Parameter Study With Weather Effects"
)

plt.tight_layout()

plt.savefig(
    "combined_coverage_with_weather.png",
    dpi=300
)

fig, axes = plt.subplots(
    1, 2,
    figsize=(16, 7),
    sharey=True,
    constrained_layout=True
)


def draw_heatmap(ax, matrix, title):

    image = ax.imshow(
        matrix,
        cmap="viridis",
        origin="lower",
        aspect="auto",
        interpolation="nearest",
        vmin=0,
        vmax=100
    )

    ax.set_xticks(
        range(0, len(capacities), 4),
        capacities[::4]
    )

    ax.set_yticks(
        range(0, len(solar_powers), 5),
        solar_powers[::5]
    )

    contours = ax.contour(
        matrix,
        levels=[85, 90, 95],
        colors="black",
        linewidths=1.5
    )

    ax.clabel(contours, fmt="%d%%", fontsize=10)

    positions = []

    for row in matrix:

        index = row.index(max(row))

        if index == len(capacities) - 1:
            positions.append(None)
        else:
            positions.append(index)

    ax.plot(
        positions,
        range(len(solar_powers)),
        color="navy",
        linestyle="--",
        linewidth=2.5,
        label="Battery Capacity Plateau"
    )

    ax.set_title(title)
    ax.set_xlabel("Battery Capacity (Wh)")
    ax.legend(loc="upper left")

    return image


draw_heatmap(
    axes[0],
    coverage_without_weather,
    "Without Weather Effects"
)

image = draw_heatmap(
    axes[1],
    coverage_matrix,
    "With Weather Effects"
)

axes[0].set_ylabel("Maximum Solar Power (W)")

fig.colorbar(
    image,
    ax=axes,
    label="Energy Demand Covered (%)"
)

fig.suptitle(
    "GridSense - Weather Impact on System Sizing"
)

fig.savefig(
    "combined_parameter_comparison.png",
    dpi=300
)

comparison_powers = [330, 340, 400, 500]

comparison_capacity = 1000

plt.figure(figsize=(12, 6))

for power in comparison_powers:

    results = run_simulation(
        use_weather=True,
        battery_capacity=comparison_capacity,
        initial_battery_energy=initial_energy,
        maximum_solar_power=power
    )

    plt.plot(
        results["times"],
        results["soc_values"],
        label=f"{power} W",
        linewidth=2
    )

plt.axvspan(
    72,
    120,
    color="gray",
    alpha=0.2,
    label="Low Solar Generation Period"
)

plt.xlabel("Elapsed Time (h)")
plt.ylabel("Battery State of Charge (%)")

plt.title("GridSense - Battery Behaviour at Different Solar Powers")

plt.xticks(range(0, 169, 24))
plt.xlim(0, 168)
plt.ylim(0, 105)

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("battery_solar_comparison.png", dpi=300)

valid_powers = []
valid_capacities = []

pareto_powers = []
pareto_capacities = []


for power, capacity, coverage in valid_systems:

    valid_powers.append(power)
    valid_capacities.append(capacity)


for power, capacity, coverage in pareto_systems:

    pareto_powers.append(power)
    pareto_capacities.append(capacity)


plt.figure(figsize=(12, 7))

plt.scatter(
    valid_powers,
    valid_capacities,
    color="gray",
    alpha=0.4,
    s=30,
    label="Feasible Systems"
)

plt.plot(
    pareto_powers,
    pareto_capacities,
    color="red",
    marker="o",
    linewidth=2,
    markersize=7,
    label="Pareto Front"
)

plt.xlabel("Maximum Solar Power (W)")
plt.ylabel("Battery Capacity (Wh)")

plt.title("GridSense - Pareto Optimisation (Minimum 95% Coverage)")

plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig("pareto_front.png", dpi=300)
plt.show()