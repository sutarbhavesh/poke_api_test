import requests
from config.config import TIMEOUT


class PokeAPIClient:
    """
    Thin wrapper around the PokeAPI REST interface.
    Centralises request logic, timeout handling, and response parsing
    so test files stay clean and readable.
    """

    def get(self, url: str, params: dict = None) -> requests.Response:
        """Send a GET request and return the raw response."""
        response = requests.get(url, params=params, timeout=TIMEOUT)
        return response

    def get_pokemon(self, identifier) -> requests.Response:
        from config.config import ENDPOINTS
        return self.get(f"{ENDPOINTS['pokemon']}/{identifier}")

    def get_pokemon_list(self, limit: int = 20, offset: int = 0) -> requests.Response:
        from config.config import ENDPOINTS
        return self.get(ENDPOINTS["pokemon"], params={"limit": limit, "offset": offset})

    def get_type(self, identifier) -> requests.Response:
        from config.config import ENDPOINTS
        return self.get(f"{ENDPOINTS['type']}/{identifier}")

    def get_ability(self, identifier) -> requests.Response:
        from config.config import ENDPOINTS
        return self.get(f"{ENDPOINTS['ability']}/{identifier}")

    def get_move(self, identifier) -> requests.Response:
        from config.config import ENDPOINTS
        return self.get(f"{ENDPOINTS['move']}/{identifier}")

    def get_item(self, identifier) -> requests.Response:
        from config.config import ENDPOINTS
        return self.get(f"{ENDPOINTS['item']}/{identifier}")

    def get_berry(self, identifier) -> requests.Response:
        from config.config import ENDPOINTS
        return self.get(f"{ENDPOINTS['berry']}/{identifier}")

    def get_generation(self, identifier) -> requests.Response:
        from config.config import ENDPOINTS
        return self.get(f"{ENDPOINTS['generation']}/{identifier}")
