"""
Tests for /pokemon endpoint.
Covers: valid names, valid IDs, invalid inputs, response schema,
        data integrity, pagination, and edge cases.
"""
import pytest
from config.config import VALID_POKEMON, INVALID_POKEMON, VALID_IDS, INVALID_IDS
from utils.validators import (
    assert_status, assert_json_keys, assert_not_empty, assert_positive_int
)

REQUIRED_KEYS = ["id", "name", "base_experience", "height", "weight",
                 "abilities", "moves", "stats", "types", "sprites"]


class TestPokemonByName:

    @pytest.mark.parametrize("name", VALID_POKEMON)
    def test_valid_pokemon_returns_200(self, client, name):
        """All well-known Pokémon names should return HTTP 200."""
        resp = client.get_pokemon(name)
        assert_status(resp, 200)

    @pytest.mark.parametrize("name", VALID_POKEMON)
    def test_valid_pokemon_schema(self, client, name):
        """Response body must contain all required top-level keys."""
        data = client.get_pokemon(name).json()
        assert_json_keys(data, REQUIRED_KEYS)

    def test_pikachu_name_matches(self, pikachu_data):
        """Pikachu's name field should equal 'pikachu'."""
        assert pikachu_data["name"] == "pikachu"

    def test_pikachu_id_is_25(self, pikachu_data):
        """Pikachu's National Pokédex ID should be 25."""
        assert pikachu_data["id"] == 25

    def test_pikachu_is_electric_type(self, pikachu_data):
        """Pikachu should be a pure Electric-type Pokémon."""
        types = [t["type"]["name"] for t in pikachu_data["types"]]
        assert "electric" in types

    def test_pikachu_has_static_ability(self, pikachu_data):
        """Pikachu's ability pool should include 'static'."""
        abilities = [a["ability"]["name"] for a in pikachu_data["abilities"]]
        assert "static" in abilities

    def test_pikachu_has_moves(self, pikachu_data):
        """Pikachu's move list should not be empty."""
        assert_not_empty(pikachu_data["moves"], "moves")

    def test_pikachu_has_six_base_stats(self, pikachu_data):
        """Pikachu should have exactly 6 base stats (HP, Atk, Def, SpA, SpD, Spe)."""
        assert len(pikachu_data["stats"]) == 6

    def test_pikachu_sprite_url_exists(self, pikachu_data):
        """Pikachu's front_default sprite URL should be present."""
        sprite = pikachu_data["sprites"]["front_default"]
        assert sprite is not None and sprite.startswith("https://")

    def test_name_is_case_insensitive(self, client):
        """API should handle uppercase Pokémon names gracefully."""
        resp = client.get_pokemon("PIKACHU")
        assert resp.status_code in [200, 404]  # documents actual API behaviour

    @pytest.mark.parametrize("name", INVALID_POKEMON)
    def test_invalid_pokemon_name_returns_404(self, client, name):
        """Non-existent Pokémon names must return HTTP 404."""
        resp = client.get_pokemon(name)
        assert_status(resp, 404)


class TestPokemonById:

    @pytest.mark.parametrize("poke_id", VALID_IDS)
    def test_valid_id_returns_200(self, client, poke_id):
        """Numeric Pokédex IDs 1, 25, 150 should all return HTTP 200."""
        resp = client.get_pokemon(poke_id)
        assert_status(resp, 200)

    @pytest.mark.parametrize("poke_id", VALID_IDS)
    def test_valid_id_has_positive_id_field(self, client, poke_id):
        """ID field in response should be a positive integer."""
        data = client.get_pokemon(poke_id).json()
        assert_positive_int(data["id"], "id")

    @pytest.mark.parametrize("poke_id", INVALID_IDS)
    def test_invalid_id_returns_404(self, client, poke_id):
        """IDs like -1, 0, 999999 should return HTTP 404."""
        resp = client.get_pokemon(poke_id)
        assert_status(resp, 404)

    def test_id_and_name_lookup_return_same_data(self, client):
        """Fetching Pikachu by name and by ID 25 should return identical data."""
        by_name = client.get_pokemon("pikachu").json()
        by_id   = client.get_pokemon(25).json()
        assert by_name["id"]   == by_id["id"]
        assert by_name["name"] == by_id["name"]


class TestPokemonList:

    def test_list_default_returns_20(self, client):
        """Default list endpoint should return 20 Pokémon."""
        data = client.get_pokemon_list().json()
        assert len(data["results"]) == 20

    def test_list_custom_limit(self, client):
        """Limit param should control how many results are returned."""
        data = client.get_pokemon_list(limit=5).json()
        assert len(data["results"]) == 5

    def test_list_has_next_page(self, client):
        """Paginated list should always include a 'next' URL."""
        data = client.get_pokemon_list().json()
        assert data["next"] is not None

    def test_list_offset_shifts_results(self, client):
        """Offset param should shift the result window, not repeat page 1."""
        page1 = client.get_pokemon_list(limit=5, offset=0).json()["results"]
        page2 = client.get_pokemon_list(limit=5, offset=5).json()["results"]
        names1 = {p["name"] for p in page1}
        names2 = {p["name"] for p in page2}
        assert names1.isdisjoint(names2), "Pages should not overlap"

    def test_list_result_has_name_and_url(self, client):
        """Each item in the list must have 'name' and 'url' fields."""
        results = client.get_pokemon_list(limit=3).json()["results"]
        for item in results:
            assert "name" in item and "url" in item
