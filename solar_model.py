
import math


def solar_power(hour):
    if hour <= 6 or hour >= 18:
        return 0

    maximum_power = 120
    angle = math.pi * (hour - 6) / 12

    return maximum_power * math.sin(angle)


def load_power(hour):
    power = 30

    if 7 <= hour < 9:
        power += 25

    if 18 <= hour < 22:
        power += 40

    return power

