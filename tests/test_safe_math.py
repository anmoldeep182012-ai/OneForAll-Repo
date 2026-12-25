import importlib.util
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "safe_math", Path(__file__).parents[1] / "Oneforall" / "utils" / "safe_math.py"
)
_safe_math = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_safe_math)
safe_calculate = _safe_math.safe_calculate


def test_basic_arithmetic():
    assert safe_calculate("(2 + 3) * 4") == 20
    assert safe_calculate("-5 + 2 ** 3") == 3


@pytest.mark.parametrize("expression", [
    "__import__('os').system('id')",
    "open('/etc/passwd').read()",
    "1 / 0",
    "2 ** 100",
    "True",
])
def test_rejects_unsafe_or_invalid_expressions(expression):
    with pytest.raises((ValueError, SyntaxError, ArithmeticError)):
        safe_calculate(expression)
