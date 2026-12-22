import unittest

from solar_model import solar_power, load_power
from weather_model import weather_factor
from multi_day_simulation import run_simulation


class TestSimulation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = run_simulation()

    def test_sunny_day_peak_power(self):
        solar = solar_power(12) * weather_factor(0)

        self.assertAlmostEqual(solar, 120.0)

    def test_cloudy_day_peak_power(self):
        solar = solar_power(12) * weather_factor(2)

        self.assertAlmostEqual(solar, 60.0)

    def test_critical_weather_factor(self):
        solar = solar_power(12) * weather_factor(3)
        load = load_power(12)

        net_power = solar - load

        self.assertAlmostEqual(net_power, 0.0)

    def test_simulation_duration(self):
        self.assertEqual(self.results["number_of_days"], 7)

    def test_simulation_steps(self):
        self.assertEqual(self.results["number_of_steps"], 2016)

    def test_energy_balance(self):
        self.assertLess(self.results["balance_error"], 1e-6)

    def test_energy_demand(self):
        self.assertAlmostEqual(
            self.results["total_load_energy"], 6510.0
        )

    def test_weather_dependent_solar_energy(self):
        self.assertAlmostEqual(
            self.results["total_solar_energy"], 4262.64, places=2
        )

    def test_battery_soc_limits(self):
        for soc in self.results["soc_values"]:
            self.assertGreaterEqual(soc, 0)
            self.assertLessEqual(soc, 100)

    def test_no_charging_on_thursday(self):
        steps_per_day = self.results["number_of_steps"] // 7

        start = 3 * steps_per_day
        end = 4 * steps_per_day

        soc = self.results["soc_values"]

        for i in range(start, end):
            self.assertLessEqual(soc[i + 1], soc[i])

    def test_demand_coverage(self):
        self.assertAlmostEqual(
            self.results["coverage"], 57.06, places=2
        )

if __name__ == "__main__":
    unittest.main()