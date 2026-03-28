"""
Tests for /item and /berry endpoints.
"""
import pytest
from config.config import VALID_ITEMS, VALID_BERRIES
from utils.validators import assert_status, assert_json_keys, assert_not_empty

ITEM_REQUIRED_KEYS  = ["id", "name", "cost", "effect_entries", "sprites"]
BERRY_REQUIRED_KEYS = ["id", "name", "growth_time", "max_harvest", "natural_gift_type"]


class TestItems:

    @pytest.mark.parametrize("item", VALID_ITEMS)
    def test_valid_item_returns_200(self, client, item):
        resp = client.get_item(item)
        assert_status(resp, 200)

    @pytest.mark.parametrize("item", VALID_ITEMS)
    def test_item_schema(self, client, item):
        data = client.get_item(item).json()
        assert_json_keys(data, ITEM_REQUIRED_KEYS)

    def test_master_ball_cost_is_zero(self, client):
        """Master Ball should not be purchasable — cost should be 0."""
        data = client.get_item("master-ball").json()
        assert data["cost"] == 0

    def test_poke_ball_has_sprite(self, client):
        """Poké Ball sprite URL should be present."""
        data = client.get_item("poke-ball").json()
        sprite = data["sprites"]["default"]
        assert sprite is not None and sprite.startswith("https://")

    def test_invalid_item_returns_404(self, client):
        resp = client.get_item("notanitem")
        assert_status(resp, 404)


class TestBerries:

    @pytest.mark.parametrize("berry", VALID_BERRIES)
    def test_valid_berry_returns_200(self, client, berry):
        resp = client.get_berry(berry)
        assert_status(resp, 200)

    @pytest.mark.parametrize("berry", VALID_BERRIES)
    def test_berry_schema(self, client, berry):
        data = client.get_berry(berry).json()
        assert_json_keys(data, BERRY_REQUIRED_KEYS)

    def test_oran_berry_growth_time_is_positive(self, client):
        """Oran Berry growth time should be a positive integer."""
        data = client.get_berry("oran").json()
        assert isinstance(data["growth_time"], int) and data["growth_time"] > 0

    def test_sitrus_berry_has_natural_gift_type(self, client):
        """Sitrus Berry should have a natural gift type defined."""
        data = client.get_berry("sitrus").json()
        assert_not_empty(data["natural_gift_type"], "natural_gift_type")

    def test_invalid_berry_returns_404(self, client):
        resp = client.get_berry("notaberry")
        assert_status(resp, 404)
