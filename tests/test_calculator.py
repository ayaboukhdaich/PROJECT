import pytest
from app.calculator import addition, multiplication

def test_addition():
    """Test de la fonction addition"""
    assert addition(2, 3) == 5
    assert addition(-1, 1) == 0
    assert addition(0, 0) == 0

def test_multiplication():
    """Test de la fonction multiplication"""
    assert multiplication(2, 3) == 6
    assert multiplication(-2, 3) == -6
    assert multiplication(0, 5) == 0