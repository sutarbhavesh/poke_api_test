"""
Tests for /move endpoint.
Covers: valid moves, schema, power/accuracy/PP values, and damage class.
"""
import pytest
from config.config import VALID_MOVES
from utils.validators import assert_status, assert_json_keys

REQUIRED_KEYS = ["id", "name", "power", "accuracy", "pp",
                 "damage_class", "type", "effect_entries"]


class TestMoves:

    @pytest.mark.parametrize("move", VALID_MOVES)
    def test_valid_move_returns_200(self, client, move):
        """All valid move names should return HTTP 200."""
        resp = client.get_move(move)
        assert_status(resp, 200)

    @pytest.mark.parametrize("move", VALID_MOVES)
    def test_move_schema(self, client, move):
        """Move response must contain all required top-level keys."""
        data = client.get_move(move).json()
        assert_json_keys(data, REQUIRED_KEYS)

    def test_thunderbolt_is_electric(self, client):
        """Thunderbolt should be an Electric-type move."""
        data = client.get_move("thunderbolt").json()
        assert data["type"]["name"] == "electric"

    def test_thunderbolt_is_special(self, client):
        """Thunderbolt should have a 'special' damage class."""
        data = client.get_move("thunderbolt").json()
        assert data["damage_class"]["name"] == "special"

    def test_thunderbolt_power_is_90(self, client):
        """Thunderbolt base power should be 90."""
        data = client.get_move("thunderbolt").json()
        assert data["power"] == 90

    def test_flamethrower_accuracy_is_100(self, client):
        """Flamethrower accuracy should be 100."""
        data = client.get_move("flamethrower").json()
        assert data["accuracy"] == 100

    def test_tackle_has_positive_pp(self, client):
        """Tackle's PP should be a positive integer."""
        data = client.get_move("tackle").json()
        assert isinstance(data["pp"], int) and data["pp"] > 0

    def test_invalid_move_returns_404(self, client):
        """A non-existent move name should return HTTP 404."""
        resp = client.get_move("notamove")
        assert_status(resp, 404)
