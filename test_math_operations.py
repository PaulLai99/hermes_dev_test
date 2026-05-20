from math_operations import square

def test_square_basic():
    """Test the basic functionality of the square function."""
    assert square(1) == 1
    assert square(2) == 4
    assert square(3) == 9
    assert square(-2) == 4 # Test negative number squaring

def test_square_zero():
    """Test squaring zero."""
    assert square(0) == 0