import importlib.util
import unittest
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "safe_math", Path(__file__).parents[1] / "Oneforall" / "utils" / "safe_math.py"
)
_SAFE_MATH = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_SAFE_MATH)
safe_calculate = _SAFE_MATH.safe_calculate


class SafeMathTests(unittest.TestCase):
    def test_basic_arithmetic(self):
        self.assertEqual(safe_calculate("(2 + 3) * 4"), 20)
        self.assertEqual(safe_calculate("-5 + 2 ** 3"), 3)

    def test_rejects_unsafe_or_invalid_expressions(self):
        expressions = [
            "__import__('os').system('id')",
            "open('/etc/passwd').read()",
            "1 / 0",
            "2 ** 100",
            "True",
        ]
        for expression in expressions:
            with self.subTest(expression=expression):
                with self.assertRaises((ValueError, SyntaxError, ArithmeticError)):
                    safe_calculate(expression)


if __name__ == "__main__":
    unittest.main()
