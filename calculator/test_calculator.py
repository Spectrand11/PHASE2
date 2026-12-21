from calculator.calculator import add,multiply,subtract,divide
import pytest

def test_add():
    assert add(2,3) == 5

def test_adds():
    assert add(-5,3) == -2

def test_subtract():
    assert subtract(20,10) == 10

def test_multi():
    assert multiply(100,0) == 0

def test_div():
    assert divide(10,-2) == -5
     

def test_multiply():
    assert multiply(10,2) == 20
    
def test_divide():
    with pytest.raises(ZeroDivisionError):
        divide(10,0)
    