# conftest.py 示例，若不需要可忽略
import pytest

@pytest.fixture(scope="session")
def setup():
    print("Setting up test environment...")
    yield
    print("Tearing down test environment...")
