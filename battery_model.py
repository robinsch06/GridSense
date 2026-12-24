import math


BATTERY_CAPACITY = 300
MAX_CHARGE_POWER = 80
MAX_DISCHARGE_POWER = 80
CHARGE_EFFICIENCY = 0.95
DISCHARGE_EFFICIENCY = 0.95


def update_battery(
    net_power,
    battery_energy,
    time_step,
    capacity=BATTERY_CAPACITY,
    maximum_charge_power=MAX_CHARGE_POWER
):

    if not all(math.isfinite(value) for value in (
        net_power, battery_energy, time_step, capacity
    )):
        raise ValueError("All inputs must be finite numbers.")

    if capacity <= 0:
        raise ValueError("Battery capacity must be positive.")

    if time_step <= 0:
        raise ValueError("Time step must be positive.")

    if not 0 <= battery_energy <= capacity:
        raise ValueError("Battery energy is outside valid limits.")

    if not math.isfinite(maximum_charge_power) or maximum_charge_power < 0:
        raise ValueError(
            "Maximum charge power must be finite and non-negative."
        )

    charge_power = 0
    discharge_power = 0

    if net_power >= 0:

        free_capacity = capacity - battery_energy

        charge_power = min(
            net_power,
            maximum_charge_power,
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

    battery_energy = max(0, min(capacity, battery_energy))

    return battery_energy, charge_power, discharge_power