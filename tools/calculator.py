import ast
from multiprocessing import Value
import operator

from tools.base import BaseTool


class CalculatorTool(BaseTool):
    name = "calculate"
    description = "Perform basic mathematical calculations"

    OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
    }

    def execute(self, expression):

        try:
            tree = ast.parse(expression, mode="eval")
            return self._evaluate(tree.body)

        except (
            ValueError,
            TypeError,
            ZeroDivisionError,
            OverflowError,
            SyntaxError,
        ) as e:
            return f"Calculation error: {e}"

    def _evaluate(self, node):

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)) and not isinstance(
                node.value, bool
            ):
                return node.value

            raise ValueError("Only numeric values are allowed")

        if isinstance(node, ast.BinOp):
            operator_type = type(node.op)

            if operator_type not in self.OPERATORS:
                raise ValueError("Operator not allowed")

            left = self._evaluate(node.left)
            right = self._evaluate(node.right)

            return self.OPERATORS[operator_type](left, right)

        if isinstance(node, ast.UnaryOp):
            operator_type = type(node.op)

            if operator_type not in self.OPERATORS:
                raise ValueError("Opetor not allowed")

            operand = self._evaluate(node.operand)

            return self.OPERATORS[operator_type](operand)

        raise ValueError("Expression not allowed")
