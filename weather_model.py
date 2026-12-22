def weather_factor(day):
    weather_factors = [
        1.00,
        0.80,
        0.50,
        0.25,
        0.35,
        0.75,
        1.00
    ]

    if type(day) is not int:
        raise TypeError("Day must be an integer.")

    if day < 0 or day >= len(weather_factors):
        raise ValueError("Day must be between 0 and 6.")

    return weather_factors[day]