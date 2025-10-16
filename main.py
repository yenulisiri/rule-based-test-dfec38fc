class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def Calculator(self):
        pass
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        self.result = a / b
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0

class CalculatorUI:
    def __init__(self, calculator: Calculator=None):
        self.calculator = calculator
    def CalculatorUI(self):
        pass
    def start(self) -> None:
        print("Welcome to the Calculator!")
        running = True
        while running:
            self.showMenu()
            choice = input("Enter your choice: ").strip()
            if choice == '6':
                running = False
            elif choice == '5':
                self.calculator.clear()
                print("Calculator cleared. Result set to 0.0")
            elif choice in ['1', '2', '3', '4']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please try again.")
        print("Goodbye!")
    def showMenu(self) -> None:
        print(f"Current Result: {self.calculator.getResult()}")
        print("\n--- Calculator Menu ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Clear")
        print("6. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    def performCalculation(self, choice: str) -> None:
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        operation_symbol = ""
        result = None
        try:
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
                print(f"{num1} {operation_symbol} {num2} = {result}")
        except ValueError as e:
            print(f"Error: {e}")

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

