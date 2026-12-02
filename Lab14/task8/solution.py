def calculate(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return b - a  # дефект: должно быть a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ValueError("Division by zero")
        return a / b
    raise ValueError("Unknown operation")