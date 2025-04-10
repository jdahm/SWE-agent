import pytest

@pytest.fixture(scope="session")
def session_fixture():
    """This is a session-scoped fixture."""
    return "session"

@pytest.fixture(scope="module")
def module_fixture():
    """This is a module-scoped fixture."""
    return "module"

@pytest.fixture(scope="function")
def function_fixture():
    """This is a function-scoped fixture."""
    return "function"

@pytest.fixture(scope="class")
def class_fixture():
    """This is a class-scoped fixture."""
    return "class"

def test_example(function_fixture):
    assert function_fixture == "function"
