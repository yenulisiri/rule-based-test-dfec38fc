# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers (FR-001).",
      "The system shall perform subtraction of two floating-point numbers (FR-002).",
      "The system shall perform multiplication of two floating-point numbers (FR-003).",
      "The system shall perform division of two floating-point numbers; raising ValueError when the divisor is zero (FR-004).",
      "The system shall maintain and store the current calculation result of the last performed operation (FR-005).",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection (FR-006).",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and the current result (FR-007).",
      "The system shall handle user menu selection (choices 1-6) and accept floating-point number input, validating input format and handling invalid entries (FR-008).",
      "The system shall execute selected operations by getting two numbers from the user, performing the operation, and displaying the result in 'num1 operator num2 = result' format (FR-009).",
      "The system shall manage application startup by displaying a welcome message and entering a main loop, continuously displaying the menu until exit is selected, and handling termination gracefully with a goodbye message (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second (Response Time).",
      "The application shall not exceed 50MB of RAM (Memory Usage).",
      "The application shall start within 3 seconds (Startup Time).",
      "The system shall handle all input errors gracefully without crashing (Error Handling).",
      "Arithmetic operations shall maintain floating-point precision (Accuracy).",
      "The system shall continue operation after handling errors (Recovery).",
      "Menu options shall be clearly labeled and numbered (Interface).",
      "The system shall provide immediate feedback for all user actions (Feedback).",
      "Error messages shall be clear and informative (Error Messages).",
      "Users shall be able to return to the main menu after each operation (Navigation).",
      "The application shall follow object-oriented design principles (Code Structure).",
      "Business logic shall be separated from the user interface (Modularity).",
      "Code shall include appropriate comments and documentation (Documentation)."
    ],
    "constraints": [
      "The application is limited to basic arithmetic operations (addition, subtraction, multiplication, division).",
      "There is no support for complex mathematical functions.",
      "It is a single-user application with no concurrent usage.",
      "There is no data persistence between application sessions.",
      "The application is limited to floating-point number precision.",
      "The application must be cross-platform (Windows, macOS, Linux).",
      "The application requires a Python 3.x environment.",
      "The interface must be a command-line terminal/console."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "control"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start application"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "display welcome message and showMenu()"
        },
        {
          "order": 3,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select '1' (Addition)"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter first number:\")"
        },
        {
          "order": 5,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter number1 (e.g., 10.5)"
        },
        {
          "order": 6,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter second number:\")"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter number2 (e.g., 5.2)"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(number1, number2)"
        },
        {
          "order": 9,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return sum (15.7)"
        },
        {
          "order": 10,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "display result '10.5 + 5.2 = 15.7'"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu() with updated result"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "User"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC_ADD"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC_SUB"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC_MUL"
          },
          {
            "name": "Perform Division",
            "alias": "UC_DIV"
          },
          {
            "name": "Clear Calculator",
            "alias": "UC_CLEAR"
          },
          {
            "name": "Exit Application",
            "alias": "UC_EXIT"
          }
        ]
      },
      "associations": [
        {
          "from": "User",
          "to": "UC_ADD"
        },
        {
          "from": "User",
          "to": "UC_SUB"
        },
        {
          "from": "User",
          "to": "UC_MUL"
        },
        {
          "from": "User",
          "to": "UC_DIV"
        },
        {
          "from": "User",
          "to": "UC_CLEAR"
        },
        {
          "from": "User",
          "to": "UC_EXIT"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-dfec38fc/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-dfec38fc/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
