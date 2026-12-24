import matplotlib.pyplot as plt

from solar_model import solar_power, load_power
from weather_model import weather_factor
from battery_model import (
    update_battery,
    BATTERY_CAPACITY,
     MAX_CHARGE_POWER,
    CHARGE_EFFICIENCY,
    DISCHARGE_EFFICIENCY
)
def run_simulation(
    use_weather=True,
    battery_capacity=BATTERY_CAPACITY,
    initial_battery_energy=150,
    maximum_solar_power=120,
    maximum_charge_power=MAX_CHARGE_POWER
):
    number_of_days = 7
    time_step = 5 / 60
    number_of_steps = int(number_of_days * 24 / time_step)

    battery_energy = initial_battery_energy

    total_solar_energy = 0
    total_load_energy = 0
    total_unmet_energy = 0
    total_unused_energy = 0
    total_battery_losses = 0

    times = [0]
    soc_values = [battery_energy / battery_capacity * 100]


    for step in range(number_of_steps):

        elapsed_hours = step * time_step
        hour_of_day = elapsed_hours % 24
        day = int(elapsed_hours // 24)

        if use_weather:
            factor = weather_factor(day)
        else:
            factor = 1.0

        solar = solar_power(hour_of_day, maximum_solar_power) * factor
        load = load_power(hour_of_day)

        net_power = solar - load
       
        battery_energy, charge_power, discharge_power = update_battery(
            net_power,
            battery_energy,
            time_step,
            capacity=battery_capacity,
            maximum_charge_power=maximum_charge_power
        )

        unmet_power = max(0, -net_power) - discharge_power
        unused_power = max(0, net_power) - charge_power

        charging_loss = (
            charge_power * time_step * (1 - CHARGE_EFFICIENCY)
        )

        discharging_loss = (
            discharge_power * time_step
            * (1 / DISCHARGE_EFFICIENCY - 1)
        )

        total_solar_energy += solar * time_step
        total_load_energy += load * time_step
        total_unmet_energy += unmet_power * time_step
        total_unused_energy += unused_power * time_step
        total_battery_losses += charging_loss + discharging_loss

        soc = battery_energy / battery_capacity * 100

        times.append((step + 1) * time_step)
        soc_values.append(soc)


    supplied_energy = total_load_energy - total_unmet_energy

    coverage = supplied_energy / total_load_energy * 100

    energy_input = total_solar_energy + initial_battery_energy

    energy_output = (
        supplied_energy
        + total_unused_energy
        + total_battery_losses
        + battery_energy
    )

    balance_error = abs(energy_input - energy_output)
    return {
        "number_of_days": number_of_days,
        "number_of_steps": number_of_steps,
        "total_solar_energy": total_solar_energy,
        "total_load_energy": total_load_energy,
        "supplied_energy": supplied_energy,
        "total_unmet_energy": total_unmet_energy,
        "total_unused_energy": total_unused_energy,
        "total_battery_losses": total_battery_losses,
        "battery_energy": battery_energy,
        "coverage": coverage,
        "balance_error": balance_error,
        "times": times,
        "soc_values": soc_values
    }

def plot_simulation(results, title, filename):

    plt.figure(figsize=(12, 5))

    plt.plot(results["times"], results["soc_values"], color="green")

    plt.title(title)
    plt.xlabel("Elapsed Time (h)")
    plt.ylabel("State of Charge (%)")

    plt.xlim(0, results["number_of_days"] * 24)
    plt.ylim(0, 100)

    plt.xticks(range(0, results["number_of_days"] * 24 + 1, 24))

    plt.grid(True)
    plt.tight_layout()

    plt.savefig(filename, dpi=300)
    plt.close()

if __name__ == "__main__":

    results = run_simulation(use_weather=True)
    results_without_weather = run_simulation(use_weather=False)

    print("GridSense - Seven-Day Simulation")
    print("--------------------------------")
    print(f"Simulation days: {results['number_of_days']}")
    print(f"Simulation steps: {results['number_of_steps']}")
    print(f"Battery capacity: {BATTERY_CAPACITY} Wh")
    print(f"Solar energy: {results['total_solar_energy']:.2f} Wh")
    print(f"Energy demand: {results['total_load_energy']:.2f} Wh")
    print(f"Supplied energy: {results['supplied_energy']:.2f} Wh")
    print(f"Unmet energy: {results['total_unmet_energy']:.2f} Wh")
    print(f"Unused energy: {results['total_unused_energy']:.2f} Wh")
    print(f"Battery losses: {results['total_battery_losses']:.2f} Wh")
    print(f"Final battery energy: {results['battery_energy']:.2f} Wh")
    print(f"Demand coverage: {results['coverage']:.2f} %")
    print(f"Energy balance error: {results['balance_error']:.10f} Wh")

    if results["balance_error"] < 1e-6:
        print("Energy balance: PASSED")
    else:
        print("Energy balance: FAILED")

    plot_simulation(
        results_without_weather,
        "GridSense - Seven-Day Battery Simulation",
        "multi_day_simulation.png"
    )

    plot_simulation(
        results,
        "GridSense - Weather-Dependent Battery Simulation",
        "weather_simulation.png"
    )
