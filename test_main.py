import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        result = self.calculator.add(12.34, 56.78)
        self.assertEqual(result, 69.12)
        self.assertEqual(self.calculator.getResult(), 69.12)

    def test_add_positive_and_negative_float(self):
        result = self.calculator.add(10.5, -5.2)
        self.assertEqual(result, 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_valid_floating_point_numbers(self):
        result = self.calculator.subtract(10.5, 5.25)
        self.assertEqual(result, 5.25)
        self.assertEqual(self.calculator.getResult(), 5.25)

    def test_subtract_negative_floating_point_numbers(self):
        result = self.calculator.subtract(-5.0, -2.5)
        self.assertEqual(result, -2.5)
        self.assertEqual(self.calculator.getResult(), -2.5)

    def test_multiply_two_positive_floats(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_a_positive_and_negative_float(self):
        result = self.calculator.multiply(-3.2, 5.0)
        self.assertEqual(result, -16.0)
        self.assertEqual(self.calculator.getResult(), -16.0)

    def test_divide_two_positive_floats(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_a_negative_float_by_a_positive_float(self):
        result = self.calculator.divide(-10.0, 2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_add_functionality_with_precision(self):
        result = self.calculator.add(1.00000001, 2.00000002)
        self.assertEqual(result, 3.00000003)
        self.assertEqual(self.calculator.getResult(), 3.00000003)

    def test_multiply_functionality_with_larger_numbers(self):
        result = self.calculator.multiply(1234567.89, 9876543.21)
        self.assertEqual(result, 12193263139126.35)
        self.assertEqual(self.calculator.getResult(), 12193263139126.35)


class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.captured_output = StringIO()

    def tearDown(self):
        self.captured_output.close()

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_addition(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("1. Addition", output)
        self.assertIn("5.0 + 3.0 = 8.0", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['2', '10', '4', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_subtraction(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("2. Subtraction", output)
        self.assertIn("10.0 - 4.0 = 6.0", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['3', '2', '4', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_multiplication(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("3. Multiplication", output)
        self.assertIn("2.0 * 4.0 = 8.0", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_division(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("4. Division", output)
        self.assertIn("10.0 / 2.0 = 5.0", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_clear(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Calculator cleared. Result set to 0.0", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_exit(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_division_by_zero(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Error: Cannot divide by zero", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['1', 'abc', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_invalid_input(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Invalid input. Please enter a valid number.", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_user_interaction_invalid_choice(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Invalid choice. Please try again.", output)
        self.assertIn("Goodbye!", output)

    @patch('builtins.input', side_effect=['1', '5', '3', '1', '2', '4', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_navigation_after_operations(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("5.0 + 3.0 = 8.0", output)
        self.assertIn("8.0 + 2.0 = 10.0", output)
        self.assertIn("Goodbye!", output)

if __name__ == '__main__':
    unittest.main()