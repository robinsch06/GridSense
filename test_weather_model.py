import unittest

from weather_model import weather_factor


class TestWeatherModel(unittest.TestCase):

    def test_sunny_day(self):
        self.assertEqual(weather_factor(0), 1.00)

    def test_cloudy_day(self):
        self.assertEqual(weather_factor(2), 0.50)

    def test_heavily_clouded_day(self):
        self.assertEqual(weather_factor(3), 0.25)

    def test_last_day(self):
        self.assertEqual(weather_factor(6), 1.00)

    def test_negative_day(self):
        with self.assertRaises(ValueError):
            weather_factor(-1)

    def test_invalid_day(self):
        with self.assertRaises(ValueError):
            weather_factor(7)

    def test_float_input(self):
        with self.assertRaises(TypeError):
            weather_factor(2.5)

    def test_string_input(self):
        with self.assertRaises(TypeError):
            weather_factor("Monday")

    def test_boolean_input(self):
        with self.assertRaises(TypeError):
            weather_factor(True)

    def test_weather_factor_range(self):
        for day in range(7):
            factor = weather_factor(day)

            self.assertGreaterEqual(factor, 0)
            self.assertLessEqual(factor, 1)


if __name__ == "__main__":
    unittest.main()