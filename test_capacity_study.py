import unittest

from multi_day_simulation import run_simulation


class TestCapacityStudy(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.capacities = list(range(100, 1001, 25))

        cls.results_without_weather = []
        cls.results_with_weather = []

        for capacity in cls.capacities:

            cls.results_without_weather.append(
                run_simulation(
                    use_weather=False,
                    battery_capacity=capacity,
                    initial_battery_energy=50
                )
            )

            cls.results_with_weather.append(
                run_simulation(
                    use_weather=True,
                    battery_capacity=capacity,
                    initial_battery_energy=50
                )
            )

    def test_energy_balance(self):

        for result in self.results_without_weather:
            self.assertLess(result["balance_error"], 1e-6)

        for result in self.results_with_weather:
            self.assertLess(result["balance_error"], 1e-6)


    def test_battery_soc_limits(self):

        for result in self.results_without_weather:
            for soc in result["soc_values"]:
                self.assertGreaterEqual(soc, 0)
                self.assertLessEqual(soc, 100)

        for result in self.results_with_weather:
            for soc in result["soc_values"]:
                self.assertGreaterEqual(soc, 0)
                self.assertLessEqual(soc, 100)

    def test_coverage_monotonicity(self):

        for i in range(1, len(self.capacities)):

            previous = self.results_without_weather[i - 1]["coverage"]
            current = self.results_without_weather[i]["coverage"]

            self.assertGreaterEqual(current, previous - 1e-9)

            previous = self.results_with_weather[i - 1]["coverage"]
            current = self.results_with_weather[i]["coverage"]

            self.assertGreaterEqual(current, previous - 1e-9)

    def test_unused_energy_monotonicity(self):

        for i in range(1, len(self.capacities)):

            previous = self.results_without_weather[i - 1]["total_unused_energy"]
            current = self.results_without_weather[i]["total_unused_energy"]

            self.assertLessEqual(current, previous + 1e-9)

            previous = self.results_with_weather[i - 1]["total_unused_energy"]
            current = self.results_with_weather[i]["total_unused_energy"]

            self.assertLessEqual(current, previous + 1e-9)

    def test_constant_energy_demand(self):

        for result in self.results_without_weather:
            self.assertAlmostEqual(
                result["total_load_energy"], 6510.0
            )

        for result in self.results_with_weather:
            self.assertAlmostEqual(
                result["total_load_energy"], 6510.0
            )

if __name__ == "__main__":
    unittest.main()