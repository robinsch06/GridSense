
import matplotlib.pyplot as plt

from solar_model import solar_power, load_power
from battery_model import update_battery


capacities = list(range(350, 501, 5))
coverage_results = []

for capacity in capacities:

    battery_energy = 150
    time_step = 5 / 60
    number_of_steps = 288

    total_load_energy = 0
    total_unmet_energy = 0

    for step in range(number_of_steps):

        hour = step * time_step

        solar = solar_power(hour)
        load = load_power(hour)

        net_power = solar - load

        battery_energy, charge_power, discharge_power = update_battery(
            net_power,
            battery_energy,
            time_step,
            capacity
        )

        unmet_power = max(0, -net_power) - discharge_power

        total_load_energy += load * time_step
        total_unmet_energy += unmet_power * time_step

    coverage = (
        (total_load_energy - total_unmet_energy)
        / total_load_energy * 100
    )

    coverage_results.append(coverage)

    print(f"{capacity} Wh: {coverage:.2f} %")


plt.figure(figsize=(10, 5))

plt.plot(capacities, coverage_results, marker="o")

plt.title("GridSense - Battery Capacity Study")
plt.xlabel("Battery Capacity (Wh)")
plt.ylabel("Energy Demand Covered (%)")

plt.ylim(90, 94)
plt.grid()

plt.savefig("capacity_study.png", dpi=300)
plt.show()
