from app.fee_calculator import calculate_fee
from decimal import Decimal
import pytest

def test_fee_calculation():
    assert calculate_fee(10) == Decimal("2.00")
    assert calculate_fee(50) == Decimal("2.00")
    assert calculate_fee(66.67) == Decimal("2.00")
    assert calculate_fee(100) == Decimal("3.00")
    assert calculate_fee(1000) == Decimal("30.00")

def test_amount_below_minimum():
    with pytest.raises(ValueError):
        calculate_fee(5)

def test_amount_above_maximum():
    with pytest.raises(ValueError):
        calculate_fee(1500)