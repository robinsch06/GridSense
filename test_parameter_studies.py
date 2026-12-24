"""GridSense tests for charging limits, weekly simulations and saved CSV results."""

import csv
import math
import unittest
from pathlib import Path

from battery_model import update_battery
from multi_day_simulation import run_simulation
from pareto_analysis import find_pareto_systems


TIME_STEP = 5 / 60  # Five minutes in hours
TARGET = 95.0


def simulate(power, capacity, charge_limit=80, use_weather=True):
    """Use the same initial energy as the three parameter studies."""
    return run_simulation(
        use_weather=use_weather,
        battery_capacity=capacity,
        initial_battery_energy=50,
        maximum_solar_power=power,
        maximum_charge_power=charge_limit,
    )


def read_rows(filename):
    """Read a saved CSV next to this test file, without running a plotting script."""
    path = Path(__file__).with_name(filename)
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        next(reader)  # Skip the column headings.
        return list(reader)


class TestBatteryChargeLimit(unittest.TestCase):

    def test_limit_reduces_charging(self):
        energy, charge, discharge = update_battery(
            120, 50, TIME_STEP, capacity=300, maximum_charge_power=40
        )
        self.assertEqual(charge, 40)
        self.assertEqual(discharge, 0)
        self.assertAlmostEqual(energy, 50 + 40 * TIME_STEP * 0.95)

    def test_limit_can_exceed_default(self):
        energy, charge, discharge = update_battery(
            150, 50, TIME_STEP, capacity=300, maximum_charge_power=120
        )
        self.assertEqual(charge, 120)
        self.assertEqual(discharge, 0)
        self.assertAlmostEqual(energy, 50 + 120 * TIME_STEP * 0.95)

    def test_charging_cannot_exceed_surplus(self):
        energy, charge, discharge = update_battery(
            15, 50, TIME_STEP, capacity=300, maximum_charge_power=40
        )
        self.assertEqual(charge, 15)
        self.assertEqual(discharge, 0)
        self.assertAlmostEqual(energy, 50 + 15 * TIME_STEP * 0.95)

    def test_nearly_full_battery_limits_charging(self):
        energy, charge, discharge = update_battery(
            150, 299, TIME_STEP, capacity=300, maximum_charge_power=120
        )
        # Only 1 Wh of storage is available.
        self.assertAlmostEqual(energy, 300)
        self.assertAlmostEqual(charge, 1 / (TIME_STEP * 0.95))
        self.assertEqual(discharge, 0)

    def test_zero_limit_stops_charging(self):
        result = update_battery(
            120, 50, TIME_STEP, capacity=300, maximum_charge_power=0
        )
        self.assertEqual(result, (50, 0, 0))

    def test_charge_limit_does_not_limit_discharge(self):
        energy, charge, discharge = update_battery(
            -120, 50, TIME_STEP, capacity=300, maximum_charge_power=40
        )
        self.assertEqual(charge, 0)
        self.assertEqual(discharge, 80)
        self.assertAlmostEqual(energy, 50 - 80 * TIME_STEP / 0.95)

    def test_invalid_charge_limits(self):
        for limit in [-1, math.nan, math.inf, -math.inf]:
            with self.subTest(limit=limit):
                with self.assertRaises(ValueError):
                    update_battery(
                        120, 50, TIME_STEP, capacity=300, maximum_charge_power=limit
                    )


class TestWeeklyChargePower(unittest.TestCase):

    def test_default_charge_limit_is_80_w(self):
        default = run_simulation(
            use_weather=True,
            battery_capacity=800,
            initial_battery_energy=50,
            maximum_solar_power=340,
        )
        explicit = simulate(340, 800, charge_limit=80)
        self.assertAlmostEqual(default["coverage"], explicit["coverage"])

    def test_charge_limit_changes_weekly_coverage(self):
        # Reference values from the seven-day weather study, in percent.
        for limit, expected in [(40, 77.923187), (80, 95.146006), (120, 95.393964)]:
            with self.subTest(limit=limit):
                result = simulate(340, 800, charge_limit=limit)
                self.assertAlmostEqual(result["coverage"], expected, delta=0.000001)

    def test_energy_balance_for_different_limits(self):
        for limit in [0, 40, 60, 80, 120, 160]:
            with self.subTest(limit=limit):
                result = simulate(340, 800, charge_limit=limit)
                self.assertLess(abs(result["balance_error"]), 0.000001)


class TestStudyExports(unittest.TestCase):
    """Check existing CSV snapshots. All three files are read-only."""

    def test_combined_grid_and_target(self):
        rows = read_rows("combined_parameter_results.csv")
        expected = [
            (power, capacity)
            for power in range(100, 501, 10)
            for capacity in range(100, 1101, 25)
        ]
        actual = []
        valid_count = 0
        for power, capacity, clear, weather, meets_target, pareto in rows:
            actual.append((int(power), int(capacity)))
            with self.subTest(power=power, capacity=capacity):
                self.assertTrue(0 <= float(clear) <= 100)
                self.assertTrue(0 <= float(weather) <= 100)
                # Compare unrounded coverage with the target.
                meets = float(weather) >= TARGET
                self.assertEqual(meets_target, str(meets))
                if meets:
                    valid_count += 1

        self.assertCountEqual(actual, expected)
        self.assertEqual(valid_count, 372)

    def test_combined_weather_columns(self):
        rows = read_rows("combined_parameter_results.csv")
        samples = [(120, 500), (340, 800), (410, 575)]
        checked = []
        for power, capacity, clear, weather, _, _ in rows:
            pair = (int(power), int(capacity))
            if pair in samples:
                with self.subTest(system=pair):
                    power, capacity = pair
                    sunny = simulate(power, capacity, use_weather=False)
                    variable = simulate(power, capacity, use_weather=True)
                    self.assertAlmostEqual(float(clear), sunny["coverage"])
                    self.assertAlmostEqual(float(weather), variable["coverage"])
                    checked.append(pair)
        self.assertCountEqual(checked, samples)

    def test_combined_pareto_front(self):
        rows = read_rows("combined_parameter_results.csv")
        valid_systems = []
        marked = []
        for power, capacity, _, weather, _, pareto in rows:
            system = (int(power), int(capacity), float(weather))
            if float(weather) >= TARGET:
                valid_systems.append(system)
            self.assertIn(pareto, ["True", "False"])
            if pareto == "True":
                marked.append(system)

        front = find_pareto_systems(valid_systems)
        self.assertCountEqual(marked, front)
        expected = [
            (310, 925), (320, 875), (330, 850), (340, 800),
            (350, 775), (360, 725), (370, 700), (380, 675),
            (390, 650), (400, 625), (410, 575), (450, 550),
        ]
        self.assertCountEqual([(p, c) for p, c, _ in front], expected)

    def test_fine_capacity_thresholds(self):
        rows = read_rows("fine_parameter_results.csv")
        powers = []
        for power, capacity, saved_coverage in rows:
            power, capacity = int(power), int(capacity)
            powers.append(power)
            with self.subTest(power=power, capacity=capacity):
                self.assertTrue(550 <= capacity <= 625)
                current = simulate(power, capacity)
                smaller = simulate(power, capacity - 1)
                self.assertAlmostEqual(float(saved_coverage), current["coverage"])
                self.assertGreaterEqual(current["coverage"], TARGET)
                self.assertLess(smaller["coverage"], TARGET)

        self.assertCountEqual(powers, range(400, 421))

    def test_charge_power_results(self):
        rows = read_rows("charge_power_results.csv")
        expected = [
            (power, capacity, limit)
            for power, capacity in [(300, 512), (340, 800)]
            for limit in [40, 60, 80, 120, 160]
        ]
        actual = []
        for power, capacity, limit, saved_coverage in rows:
            power, capacity, limit = int(power), int(capacity), int(limit)
            actual.append((power, capacity, limit))
            with self.subTest(power=power, capacity=capacity, limit=limit):
                result = simulate(power, capacity, charge_limit=limit)
                self.assertAlmostEqual(float(saved_coverage), result["coverage"])

        self.assertCountEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
