
import matplotlib.pyplot as plt

from solar_model import solar_power, load_power
from battery_model import update_battery, BATTERY_CAPACITY


time_step = 5 / 60
number_of_steps = int(24 / time_step)

initial_battery_energy = 150
battery_energy = initial_battery_energy

total_solar_energy = 0
total_load_energy = 0
total_unused_energy = 0
total_unmet_energy = 0
total_battery_losses = 0

times = [0]
soc_values = [battery_energy / BATTERY_CAPACITY * 100]


for step in range(number_of_steps):

    hour = step * time_step

    solar = solar_power(hour)
    load = load_power(hour)

    net_power = solar - load

    battery_energy, charge_power, discharge_power = update_battery(
        net_power,
        battery_energy,
        time_step
    )

    unused_power = max(0, net_power) - charge_power
    unmet_power = max(0, -net_power) - discharge_power

    charging_loss = charge_power * time_step * (1 - 0.95)
    discharging_loss = discharge_power * time_step * (1 / 0.95 - 1)

    total_solar_energy += solar * time_step
    total_load_energy += load * time_step
    total_unused_energy += unused_power * time_step
    total_unmet_energy += unmet_power * time_step

    total_battery_losses += charging_loss + discharging_loss

    soc = battery_energy / BATTERY_CAPACITY * 100

    times.append((step + 1) * time_step)
    soc_values.append(soc)


supplied_energy = total_load_energy - total_unmet_energy

coverage = supplied_energy / total_load_energy * 100

print("=== GRIDSENSE ENERGY REPORT ===")

print(f"Solar production: {total_solar_energy:.2f} Wh")
print(f"Energy demand: {total_load_energy:.2f} Wh")
print(f"Supplied energy: {supplied_energy:.2f} Wh")
print(f"Unmet demand: {total_unmet_energy:.2f} Wh")
print(f"Unused solar energy: {total_unused_energy:.2f} Wh")
print(f"Battery losses: {total_battery_losses:.2f} Wh")
print(f"Energy demand covered: {coverage:.2f} %")

energy_input = total_solar_energy + initial_battery_energy

energy_output = (
    supplied_energy
    + total_unused_energy
    + total_battery_losses
    + battery_energy
)

balance_error = abs(energy_input - energy_output)

print(f"Energy input: {energy_input:.4f} Wh")
print(f"Energy output: {energy_output:.4f} Wh")
print(f"Balance error: {balance_error:.6f} Wh")

if balance_error < 0.000001:
    print("Energy balance check: PASSED")
else:
    print("Energy balance check: FAILED")


plt.figure(figsize=(10, 5))

plt.plot(times, soc_values, color="green")

plt.title("GridSense - Simulated Battery State of Charge")
plt.xlabel("Time (h)")
plt.ylabel("State of Charge (%)")

plt.xlim(0, 24)
plt.ylim(0, 100)

plt.grid()

plt.savefig("battery_soc.png", dpi=300)
plt.show()
