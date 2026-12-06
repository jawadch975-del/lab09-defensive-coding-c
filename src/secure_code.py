import ast
import operator

allowed_operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv
}

def safe_calculate(expression):
    try:
        tree = ast.parse(expression, mode="eval")

        if not isinstance(tree.body, ast.BinOp):
            raise ValueError("Only basic calculations are allowed")

        left = tree.body.left
        right = tree.body.right
        op = tree.body.op

        if not isinstance(left, ast.Constant) or not isinstance(right, ast.Constant):
            raise ValueError("Only numbers are allowed")

        if not isinstance(left.value, (int, float)) or not isinstance(right.value, (int, float)):
            raise ValueError("Only numbers are allowed")

        if type(op) not in allowed_operators:
            raise ValueError("Operator not allowed")

        if abs(left.value) > 1000000 or abs(right.value) > 1000000:
            raise ValueError("Number is too large")

        return allowed_operators[type(op)](left.value, right.value)

    except ZeroDivisionError:
        return "Cannot divide by zero"
    except Exception:
        return "Invalid calculation"

expression = input("Enter a calculation (example: 5 + 3): ")
print("Result:", safe_calculate(expression))