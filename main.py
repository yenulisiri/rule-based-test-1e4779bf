class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        self.result = 0.0
        print("Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"Operation: {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"Operation: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"Operation: {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        self.result = a / b
        print(f"Operation: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        print(f"Current stored result queried: {self.result}")
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator state cleared. Result reset to 0.0.")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, 1=None):
        self.calculator = calculator
        self.1 = 1
    def __init__(self):
        self.calculator = Calculator()
        print("CalculatorUI initialized and ready.")
    def start(self) -> None:
        print("Welcome to the Console Calculator Application!")
        while True:
            self.showMenu()
            choice = input("Enter your choice (1-7): ").strip()
            if choice == '7':
                print("Exiting application. Goodbye!")
                break
            elif choice == '6':
                self.calculator.clear()
                print("Calculator state has been reset.")
            elif choice in ('1', '2', '3', '4', '5'):
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
            print("\\n" + "="*40 + "\\n") # Separator for better readability
    def showMenu(self) -> None:
        print("--- Calculator Menu ---")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Get Current Result")
        print("6. Clear Calculator State")
        print("7. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt).strip())
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.")
    def performCalculation(self, choice: str) -> None:
        if choice == '5':
            current_result = self.calculator.getResult()
            print(f"Current result: {current_result}")
            return
        try:
            num1 = self.getNumberInput("Enter first number: ")
            num2 = self.getNumberInput("Enter second number: ")
            result = None
            operation_symbol = ""
            if choice == '1':
                result = self.calculator.add(num1, num2)
                operation_symbol = "+"
            elif choice == '2':
                result = self.calculator.subtract(num1, num2)
                operation_symbol = "-"
            elif choice == '3':
                result = self.calculator.multiply(num1, num2)
                operation_symbol = "*"
            elif choice == '4':
                result = self.calculator.divide(num1, num2)
                operation_symbol = "/"
            if result is not None:
                print(f"Calculation: {num1} {operation_symbol} {num2} = {result}")
            else:
                print("Operation could not be performed.")
        except ZeroDivisionError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred during calculation: {e}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

