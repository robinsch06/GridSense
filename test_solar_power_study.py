import unittest

from multi_day_simulation import run_simulation


class TestSolarPowerStudy(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.solar_powers = list(range(100, 501, 10))

        cls.results_without_weather = []
        cls.results_with_weather = []

        for power in cls.solar_powers:

            cls.results_without_weather.append(
                run_simulation(
                    use_weather=False,
                    battery_capacity=512,
                    initial_battery_energy=50,
                    maximum_solar_power=power
                )
            )

            cls.results_with_weather.append(
                run_simulation(
                    use_weather=True,
                    battery_capacity=512,
                    initial_battery_energy=50,
                    maximum_solar_power=power
                )
            )

    def test_energy_balance(self):

        for result in self.results_without_weather:

            self.assertLess(result["balance_error"], 1e-6)

        for result in self.results_with_weather:

            self.assertLess(result["balance_error"], 1e-6)


    def test_solar_energy_proportionality(self):

        for results in (
            self.results_without_weather,
            self.results_with_weather
        ):

            for power in self.solar_powers:

                if power * 2 in self.solar_powers:

                    i = self.solar_powers.index(power)
                    j = self.solar_powers.index(power * 2)

                    energy_1 = results[i]["total_solar_energy"]
                    energy_2 = results[j]["total_solar_energy"]

                    self.assertGreater(energy_1, 0)

                    self.assertAlmostEqual(
                        energy_2,
                        energy_1 * 2,
                        delta=1e-6
                    )
    def test_coverage_monotonicity(self):

        for results in (
            self.results_without_weather,
            self.results_with_weather
        ):

            for i in range(1, len(results)):

                previous_coverage = results[i - 1]["coverage"]
                current_coverage = results[i]["coverage"]

                self.assertGreaterEqual(
                    current_coverage,
                    previous_coverage
                )

    def test_unmet_energy_monotonicity(self):

        for results in (
            self.results_without_weather,
            self.results_with_weather
        ):

            for i in range(1, len(results)):

                previous_unmet = results[i - 1]["total_unmet_energy"]
                current_unmet = results[i]["total_unmet_energy"]

                self.assertLessEqual(
                    current_unmet,
                    previous_unmet
                )

    def test_unused_energy_monotonicity(self):

        for results in (
            self.results_without_weather,
            self.results_with_weather
        ):

            for i in range(1, len(results)):

                previous_unused = results[i - 1]["total_unused_energy"]
                current_unused = results[i]["total_unused_energy"]

                self.assertGreaterEqual(
                    current_unused,
                    previous_unused
                )

    def test_weather_effect(self):

        for i in range(len(self.solar_powers)):

            without_weather = self.results_without_weather[i]
            with_weather = self.results_with_weather[i]

            self.assertLess(
                with_weather["total_solar_energy"],
                without_weather["total_solar_energy"]
            )

            self.assertLessEqual(
                with_weather["coverage"],
                without_weather["coverage"]
            )