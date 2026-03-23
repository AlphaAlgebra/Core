import pytest
from src.alpha_algebra.engine import AlphaEngine

@pytest.fixture
def engine():
    """Setup the engine for automated testing."""
    return AlphaEngine()

def test_calculus_logic(engine):
    """Verify d/dx(x^2 + sin(x)) == 2x + cos(x)"""
    result = engine.verify_derivative("x**2 + sin(x)")
    assert str(result['verified_form']) == "2*x + cos(x)"
    assert result['status'] == "SUCCESS"

def test_constant_rule(engine):
    """Verify d/dx(constant) == 0."""
    result = engine.verify_derivative("500")
    assert str(result['verified_form']) == "0"
