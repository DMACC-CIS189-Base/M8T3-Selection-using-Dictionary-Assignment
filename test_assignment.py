import pytest
import ast
import importlib

# Test to check for file docstring
def test_file_docstring():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    docstring = ast.get_docstring(tree)
    assert docstring is not None, "DMACC Student, there does not appear to be a docstring at the top of your file. Please add a docstring explaining what your code does."

# Tests for switch_level function
def test_switch_level_N():
    from assignment import switch_level
    result = switch_level('N')
    expected = 150
    assert result == expected, f"DMACC Student, the function 'switch_level' did not return the expected value for input 'N'.\nExpected: {expected}\nActual: {result}\nPlease check your logic."

def test_switch_level_B():
    from assignment import switch_level
    result = switch_level('B')
    expected = 50
    assert result == expected, f"DMACC Student, the function 'switch_level' did not return the expected value for input 'B'.\nExpected: {expected}\nActual: {result}\nPlease check your logic."

def test_switch_level_E():
    from assignment import switch_level
    result = switch_level('E')
    expected = 300
    assert result == expected, f"DMACC Student, the function 'switch_level' did not return the expected value for input 'E'.\nExpected: {expected}\nActual: {result}\nPlease check your logic."

def test_switch_level_A():
    from assignment import switch_level
    result = switch_level('A')
    expected = 500
    assert result == expected, f"DMACC Student, the function 'switch_level' did not return the expected value for input 'A'.\nExpected: {expected}\nActual: {result}\nPlease check your logic."

def test_switch_level_J():
    from assignment import switch_level
    result = switch_level('J')
    expected = -1
    assert result == expected, f"DMACC Student, the function 'switch_level' did not return the expected value for input 'J'.\nExpected: {expected}\nActual: {result}\nPlease check your logic."

if __name__ == "__main__":
    pytest.main()