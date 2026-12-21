
import matplotlib.pyplot as plt

from solar_model import solar_power, load_power
from battery_model import update_battery, BATTERY_CAPACITY


time_step = 5 / 60
number_of_steps = int(24 / time_step)

battery_energy = 150

times = [0]
soc_values = [battery_energy / BATTERY_CAPACITY * 100]

for step in range(number_of_steps):

    hour = step * time_step

    solar = solar_power(hour)
    load = load_power(hour)

    net_power = solar - load

    battery_energy = update_battery(
        net_power,
        battery_energy,
        time_step
    )

    soc = battery_energy / BATTERY_CAPACITY * 100

    times.append((step + 1) * time_step)
    soc_values.append(soc)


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
