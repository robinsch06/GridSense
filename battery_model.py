BATTERY_CAPACITY = 300
MAX_CHARGE_POWER = 80
MAX_DISCHARGE_POWER = 80

CHARGE_EFFICIENCY = 0.95
DISCHARGE_EFFICIENCY = 0.95


def update_battery(net_power, battery_energy, time_step, capacity=BATTERY_CAPACITY):
    charge_power = 0
    discharge_power = 0
    if net_power >= 0:

        free_capacity = capacity - battery_energy

        charge_power = min(
            net_power,
            MAX_CHARGE_POWER,
            free_capacity / (time_step * CHARGE_EFFICIENCY)
        )

        battery_energy += (
            charge_power * time_step * CHARGE_EFFICIENCY
        )

    else:

        discharge_power = min(
            abs(net_power),
            MAX_DISCHARGE_POWER,
            battery_energy * DISCHARGE_EFFICIENCY / time_step
        )

        battery_energy -= (
            discharge_power * time_step / DISCHARGE_EFFICIENCY
        )

    return battery_energy, charge_power, discharge_power
