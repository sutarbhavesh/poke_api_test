import pytest
from utils.api_client import PokeAPIClient


@pytest.fixture(scope="session")
def client():
    """
    Session-scoped API client — one instance shared across all tests.
    Avoids creating a new requests session per test.
    """
    return PokeAPIClient()


@pytest.fixture(scope="session")
def pikachu(client):
    """Pre-fetched Pikachu response — reused by multiple test modules."""
    return client.get_pokemon("pikachu")


@pytest.fixture(scope="session")
def pikachu_data(pikachu):
    return pikachu.json()
