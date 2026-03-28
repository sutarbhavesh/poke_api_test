"""
Tests for /type endpoint.
Covers: valid types, schema validation, damage relations, and type matchups.
"""
import pytest
from config.config import VALID_TYPES
from utils.validators import assert_status, assert_json_keys, assert_not_empty

REQUIRED_KEYS = ["id", "name", "damage_relations", "pokemon", "moves"]
DAMAGE_RELATION_KEYS = [
    "double_damage_from", "double_damage_to",
    "half_damage_from", "half_damage_to",
    "no_damage_from", "no_damage_to"
]


class TestPokemonTypes:

    @pytest.mark.parametrize("type_name", VALID_TYPES)
    def test_valid_type_returns_200(self, client, type_name):
        """All core Pokémon types should return HTTP 200."""
        resp = client.get_type(type_name)
        assert_status(resp, 200)

    @pytest.mark.parametrize("type_name", VALID_TYPES)
    def test_type_schema(self, client, type_name):
        """Type response must contain all required top-level keys."""
        data = client.get_type(type_name).json()
        assert_json_keys(data, REQUIRED_KEYS)

    def test_fire_type_damage_relations(self, client):
        """Fire type should have complete damage relation structure."""
        data = client.get_type("fire").json()
        assert_json_keys(data["damage_relations"], DAMAGE_RELATION_KEYS)

    def test_fire_is_weak_to_water(self, client):
        """Fire type should take double damage from Water."""
        data = client.get_type("fire").json()
        double_damage_from = [t["name"] for t in data["damage_relations"]["double_damage_from"]]
        assert "water" in double_damage_from

    def test_electric_no_damage_to_ground(self, client):
        """Electric type should deal no damage to Ground type."""
        data = client.get_type("electric").json()
        no_damage_to = [t["name"] for t in data["damage_relations"]["no_damage_to"]]
        assert "ground" in no_damage_to

    def test_type_has_pokemon_list(self, client):
        """Each type should have a non-empty list of Pokémon."""
        data = client.get_type("fire").json()
        assert_not_empty(data["pokemon"], "pokemon")

    def test_invalid_type_returns_404(self, client):
        """A made-up type name should return HTTP 404."""
        resp = client.get_type("faketype")
        assert_status(resp, 404)
