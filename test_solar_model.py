import unittest

from solar_model import solar_power, load_power


class TestSolarModel(unittest.TestCase):

    def test_solar_at_night(self):

        self.assertAlmostEqual(solar_power(0), 0)
        self.assertAlmostEqual(solar_power(23), 0)


    def test_solar_at_sunrise(self):

        self.assertAlmostEqual(solar_power(6), 0)


    def test_solar_at_sunset(self):

        self.assertAlmostEqual(solar_power(18), 0)


    def test_solar_at_noon(self):

        self.assertAlmostEqual(solar_power(12), 120)


    def test_solar_symmetry(self):

        self.assertAlmostEqual(
            solar_power(9),
            solar_power(15)
        )


    def test_solar_intermediate_power(self):

        self.assertAlmostEqual(solar_power(8), 60)


    def test_solar_power_limits(self):

        for step in range(289):

            hour = step / 12
            power = solar_power(hour)

            self.assertGreaterEqual(power, 0)
            self.assertLessEqual(power, 120)


class TestLoadModel(unittest.TestCase):

    def test_base_load(self):

        self.assertAlmostEqual(load_power(0), 30)
        self.assertAlmostEqual(load_power(12), 30)


    def test_morning_load(self):

        self.assertAlmostEqual(load_power(8), 55)


    def test_evening_load(self):

        self.assertAlmostEqual(load_power(20), 70)


    def test_morning_transition(self):

        self.assertAlmostEqual(load_power(6.99), 30)
        self.assertAlmostEqual(load_power(7), 55)
        self.assertAlmostEqual(load_power(8.99), 55)
        self.assertAlmostEqual(load_power(9), 30)


    def test_evening_transition(self):

        self.assertAlmostEqual(load_power(17.99), 30)
        self.assertAlmostEqual(load_power(18), 70)
        self.assertAlmostEqual(load_power(21.99), 70)
        self.assertAlmostEqual(load_power(22), 30)


    def test_daily_energy_demand(self):

        time_step = 5 / 60
        total_energy = 0

        for step in range(288):

            hour = step * time_step
            total_energy += load_power(hour) * time_step

        self.assertAlmostEqual(total_energy, 930)


if __name__ == "__main__":
    unittest.main()