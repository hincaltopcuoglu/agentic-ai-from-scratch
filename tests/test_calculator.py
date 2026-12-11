from tools.calculator import CalculatorTool

calculator = CalculatorTool()

result = calculator.execute("1250 + 3750")

print(result)

print(calculator.execute("1250 + 3750"))
print(calculator.execute("10 * 5"))
print(calculator.execute("10 / 0"))
print(calculator.execute("__import__('os')"))
