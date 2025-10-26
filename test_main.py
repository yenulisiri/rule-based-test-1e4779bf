import unittest
from unittest.mock import patch, call
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        result = self.calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.result, 8.0)

    def test_subtract(self):
        result = self.calculator.subtract(5.0, 3.0)
        self.assertEqual(result, 2.0)
        self.assertEqual(self.calculator.result, 2.0)

    def test_multiply(self):
        result = self.calculator.multiply(5.0, 3.0)
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.result, 15.0)

    def test_divide(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.result, 5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calculator.divide(10.0, 0.0)

    def test_getResult(self):
        self.calculator.add(5.0, 3.0)
        result = self.calculator.getResult()
        self.assertEqual(result, 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.result, 0.0)


class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui.calculator = self.calculator  # Ensure UI uses our test calculator

    @patch('builtins.input', side_effect=['1', '10.0', '5.0', '7'])
    @patch('builtins.print')
    def test_add_operation(self, mock_print, mock_input):
        self.ui.start()
        calls = [
            call('Welcome to the Console Calculator Application!'),
            call('--- Calculator Menu ---'),
            call('1. Add'),
            call('2. Subtract'),
            call('3. Multiply'),
            call('4. Divide'),
            call('5. Get Current Result'),
            call('6. Clear Calculator State'),
            call('7. Exit'),
            call('-----------------------'),
            call('Operation: 10.0 + 5.0 = 15.0'),
            call('\\n========================================\\n'),
            call('Exiting application. Goodbye!')
        ]
        mock_print.assert_has_calls(calls)
        self.assertEqual(self.calculator.result, 15.0)

    @patch('builtins.input', side_effect=['2', '10.0', '5.0', '7'])
    @patch('builtins.print')
    def test_subtract_operation(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.result, 5.0)

    @patch('builtins.input', side_effect=['3', '10.0', '5.0', '7'])
    @patch('builtins.print')
    def test_multiply_operation(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.result, 50.0)

    @patch('builtins.input', side_effect=['4', '10.0', '5.0', '7'])
    @patch('builtins.print')
    def test_divide_operation(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(self.calculator.result, 2.0)

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '7'])
    @patch('builtins.print')
    def test_divide_by_zero_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Error: Division by zero is not allowed.')
        self.assertEqual(self.calculator.result, 0.0)

    @patch('builtins.input', side_effect=['5', '7'])
    @patch('builtins.print')
    def test_get_result_operation(self, mock_print, mock_input):
        self.calculator.add(10.0, 5.0)
        self.ui.start()
        mock_print.assert_called_with(f"Current result: {15.0}")

    @patch('builtins.input', side_effect=['6', '7'])
    @patch('builtins.print')
    def test_clear_operation(self, mock_print, mock_input):
        self.calculator.add(10.0, 5.0)
        self.ui.start()
        self.assertEqual(self.calculator.result, 0.0)

    @patch('builtins.input', side_effect=['8', '7'])
    @patch('builtins.print')
    def test_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid choice. Please enter a number between 1 and 7.")

    @patch('builtins.input', side_effect=['1', 'abc', '10.0', '5.0', '7'])
    @patch('builtins.print')
    def test_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid input. Please enter a valid floating-point number.")

    @patch('builtins.input', side_effect=['7'])
    @patch('builtins.print')
    def test_exit_application(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with('Exiting application. Goodbye!')