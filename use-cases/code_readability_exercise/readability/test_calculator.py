import unittest
from calculator import calculate_compound_interest


class TestCalculator(unittest.TestCase):

    def test_basic_calculation(self):
        result = calculate_compound_interest(1000, 10, 1)
        
        self.assertIn('final_amount', result)
        self.assertIn('interest_earned', result)
        self.assertIn('total_contributions', result)

    def test_no_additional_contributions(self):
        result = calculate_compound_interest(1000, 10, 2)
        
        self.assertGreater(result['final_amount'], 1000)
        self.assertEqual(result['total_contributions'], 1000)

    def test_with_additional_contributions(self):
        result = calculate_compound_interest(1000, 10, 3, additional=100)
        
        expected_contributions = 1000 + (100 * (3 - 1))
        self.assertEqual(result['total_contributions'], expected_contributions)

    def test_zero_interest(self):
        result = calculate_compound_interest(1000, 0, 2)
        
        self.assertEqual(result['final_amount'], 1000)
        self.assertEqual(result['interest_earned'], 0)

    def test_high_frequency(self):
        result = calculate_compound_interest(1000, 10, 1, frequency=365)
        
        self.assertGreater(result['final_amount'], 1000)


if __name__ == '__main__':
    unittest.main()