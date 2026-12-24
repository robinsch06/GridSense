import unittest

from pareto_analysis import find_pareto_systems


class TestParetoAnalysis(unittest.TestCase):

    def test_dominated_system_removed(self):

        system_d = (450, 550, 95.19)
        system_e = (500, 550, 96.17)

        systems = [system_d, system_e]

        result = find_pareto_systems(systems)

        self.assertEqual(result, [system_d])


    def test_same_power_keeps_smaller_battery(self):

        small = (400, 625, 95.34)
        large = (400, 800, 97.88)

        result = find_pareto_systems([large, small])

        self.assertEqual(result, [small])


    def test_dominated_in_both_dimensions(self):

        smaller = (340, 800, 95.15)
        larger = (400, 900, 97.88)

        result = find_pareto_systems([smaller, larger])

        self.assertEqual(result, [smaller])


    def test_tradeoff_keeps_both_systems(self):

        system_c = (400, 625, 95.34)
        system_d = (450, 550, 95.19)

        result = find_pareto_systems([system_c, system_d])

        self.assertEqual(result, [system_c, system_d])


    def test_unsorted_input(self):

        a = (310, 925, 95.25)
        b = (350, 775, 95.28)
        c = (400, 625, 95.34)

        result = find_pareto_systems([c, a, b])

        self.assertEqual(result, [a, b, c])


    def test_mixed_systems(self):

        a = (400, 625, 95.34)
        b = (410, 575, 95.00)
        c = (420, 575, 95.29)
        d = (450, 550, 95.19)
        e = (500, 550, 96.17)

        result = find_pareto_systems([e, b, c, a, d])

        self.assertEqual(result, [a, b, d])


    def test_duplicate_system(self):

        system = (410, 575, 95.00)

        result = find_pareto_systems([system, system])

        self.assertEqual(result, [system])


    def test_empty_list(self):

        result = find_pareto_systems([])

        self.assertEqual(result, [])


    def test_single_system(self):

        system = (340, 800, 95.15)

        result = find_pareto_systems([system])

        self.assertEqual(result, [system])


    def test_input_list_unchanged(self):

        systems = [(500, 550, 96.17), (450, 550, 95.19)]

        original = systems.copy()

        find_pareto_systems(systems)

        self.assertEqual(systems, original)


if __name__ == "__main__":
    unittest.main()