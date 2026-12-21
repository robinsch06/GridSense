import unittest

from battery_model import update_battery


class TestBatteryModel(unittest.TestCase):

    def test_normal_charging(self):

        energy, charge, discharge = update_battery(
            50, 150, 1
        )

        self.assertAlmostEqual(energy, 197.5)
        self.assertAlmostEqual(charge, 50)
        self.assertAlmostEqual(discharge, 0)


    def test_normal_discharging(self):

        energy, charge, discharge = update_battery(
            -50, 150, 1
        )

        self.assertAlmostEqual(energy, 150 - 50 / 0.95)
        self.assertAlmostEqual(charge, 0)
        self.assertAlmostEqual(discharge, 50)


    def test_full_battery(self):

        energy, charge, discharge = update_battery(
            50, 300, 1
        )

        self.assertAlmostEqual(energy, 300)
        self.assertAlmostEqual(charge, 0)
        self.assertAlmostEqual(discharge, 0)


    def test_empty_battery(self):

        energy, charge, discharge = update_battery(
            -50, 0, 1
        )

        self.assertAlmostEqual(energy, 0)
        self.assertAlmostEqual(charge, 0)
        self.assertAlmostEqual(discharge, 0)


    def test_maximum_charge_power(self):

        energy, charge, discharge = update_battery(
            200, 100, 1
        )

        self.assertAlmostEqual(energy, 176)
        self.assertAlmostEqual(charge, 80)
        self.assertAlmostEqual(discharge, 0)


    def test_maximum_discharge_power(self):

        energy, charge, discharge = update_battery(
            -200, 200, 1
        )

        self.assertAlmostEqual(energy, 200 - 80 / 0.95)
        self.assertAlmostEqual(charge, 0)
        self.assertAlmostEqual(discharge, 80)


    def test_nearly_full_battery(self):

        energy, charge, discharge = update_battery(
            50, 290, 1
        )

        self.assertAlmostEqual(energy, 300)
        self.assertAlmostEqual(charge, 10 / 0.95)
        self.assertAlmostEqual(discharge, 0)


    def test_nearly_empty_battery(self):

        energy, charge, discharge = update_battery(
            -50, 10, 1
        )

        self.assertAlmostEqual(energy, 0)
        self.assertAlmostEqual(charge, 0)
        self.assertAlmostEqual(discharge, 9.5)


    def test_zero_net_power(self):

        energy, charge, discharge = update_battery(
            0, 150, 1
        )

        self.assertAlmostEqual(energy, 150)
        self.assertAlmostEqual(charge, 0)
        self.assertAlmostEqual(discharge, 0)


    def test_custom_capacity(self):

        energy, charge, discharge = update_battery(
            50, 390, 1, 400
        )

        self.assertAlmostEqual(energy, 400)
        self.assertAlmostEqual(charge, 10 / 0.95)
        self.assertAlmostEqual(discharge, 0)

    def test_negative_battery_energy(self):

        with self.assertRaises(ValueError):
            update_battery(50, -100, 1)


    def test_energy_above_capacity(self):

        with self.assertRaises(ValueError):
            update_battery(50, 400, 1)


    def test_zero_time_step(self):

        with self.assertRaises(ValueError):
            update_battery(50, 150, 0)


    def test_negative_time_step(self):

        with self.assertRaises(ValueError):
            update_battery(50, 150, -1)


    def test_zero_capacity(self):

        with self.assertRaises(ValueError):
            update_battery(50, 0, 1, 0)


    def test_negative_capacity(self):

        with self.assertRaises(ValueError):
            update_battery(50, 150, 1, -300)


    def test_infinite_net_power(self):

        with self.assertRaises(ValueError):
            update_battery(float("inf"), 150, 1)


    def test_nan_input(self):

        with self.assertRaises(ValueError):
            update_battery(float("nan"), 150, 1)




if __name__ == "__main__":
    unittest.main()