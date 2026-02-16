import pytest
from src.validation import validate_symbol, validate_quantity, validate_price, validate_side

def test_validate_symbol():
    assert validate_symbol("BTCUSDT") is True
    assert validate_symbol("ethusdt") is True  
    assert validate_symbol("123") is False
    assert validate_symbol("") is False
    assert validate_symbol(None) is False

def test_validate_quantity():
    assert validate_quantity(0.01) is True
    assert validate_quantity("1.5") is True
    assert validate_quantity(0) is False
    assert validate_quantity(-1) is False
    assert validate_quantity("abc") is False

def test_validate_price():
    assert validate_price(45000) is True
    assert validate_price("45000.50") is True
    assert validate_price(0) is False
    assert validate_price(-500) is False
    assert validate_price("nan") is False

def test_validate_side():
    assert validate_side("BUY") is True
    assert validate_side("sell") is True
    assert validate_side("HOLD") is False
    assert validate_side("") is False
