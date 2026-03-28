"""
Tests for /ability endpoint.
Covers: valid abilities, schema validation, effect entries, and Pokémon associations.
"""
import pytest
from config.config import VALID_ABILITIES
from utils.validators import assert_status, assert_json_keys, assert_not_empty

REQUIRED_KEYS = ["id", "name", "effect_entries", "pokemon", "generation"]


class TestAbilities:

    @pytest.mark.parametrize("ability", VALID_ABILITIES)
    def test_valid_ability_returns_200(self, client, ability):
        """All valid ability names should return HTTP 200."""
        resp = client.get_ability(ability)
        assert_status(resp, 200)

    @pytest.mark.parametrize("ability", VALID_ABILITIES)
    def test_ability_schema(self, client, ability):
        """Ability response must contain all required top-level keys."""
        data = client.get_ability(ability).json()
        assert_json_keys(data, REQUIRED_KEYS)

    def test_static_has_english_effect(self, client):
        """Static ability should have at least one English effect entry."""
        data = client.get_ability("static").json()
        english = [e for e in data["effect_entries"] if e["language"]["name"] == "en"]
        assert len(english) >= 1, "Expected at least one English effect entry"

    def test_static_effect_text_not_empty(self, client):
        """Static ability's English effect text should not be blank."""
        data = client.get_ability("static").json()
        english = [e for e in data["effect_entries"] if e["language"]["name"] == "en"]
        assert english[0]["effect"].strip() != ""

    def test_ability_linked_to_pokemon(self, client):
        """Each ability should reference at least one Pokémon."""
        data = client.get_ability("static").json()
        assert_not_empty(data["pokemon"], "pokemon")

    def test_invalid_ability_returns_404(self, client):
        """A non-existent ability name should return HTTP 404."""
        resp = client.get_ability("notanability")
        assert_status(resp, 404)
