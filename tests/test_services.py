from services import build_hello_message
import pytest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

def test_build_hello_message():
    result = build_hello_message("Alice","Dupont")
    assert result == "Hello Alice Dupont"

# Missing values testing
def test_missing_first_name():
    with pytest.raises(ValueError):
        build_hello_message(None, "Dupont")
def test_missing_name():
    with pytest.raises(ValueError):
        build_hello_message("Alice", None)

# Empty fields testing
def test_empty_first_name():
    with pytest.raises(ValueError):
        build_hello_message("", "Dupont")
def test_empty_name():
    with pytest.raises(ValueError):
        build_hello_message("Alice", "")

# Wrong types testing

@pytest.mark.parametrize("invalid_type", [123, [], {}, 4.5, ()])
def test_invalid_type_first_name(invalid_type):
    with pytest.raises(ValueError):
        build_hello_message(invalid_type, "Dupont")

@pytest.mark.parametrize("invalid_type", [123, [], {}, 4.5, ()])
def test_invalid_type_name(invalid_type):
    with pytest.raises(ValueError):
        build_hello_message("Alice", invalid_type)