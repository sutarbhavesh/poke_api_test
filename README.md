# PokeAPI Test Framework

A production-grade API test automation framework built with **Python**, **Pytest**, and **Requests** — targeting the [PokéAPI](https://pokeapi.co/), the world's most comprehensive open Pokémon REST API. 

Built by [Bhavesh Sutar](https://github.com/sutarbhavesh) as a demonstration of clean, scalable test architecture for digital product platforms.

---

## What This Tests

| Endpoint | Coverage |
|---|---|
| `/pokemon` | Valid names, IDs, pagination, schema, data integrity, edge cases |
| `/type` | Type schema, damage relations, type matchups (Fire vs Water, Electric vs Ground) |
| `/ability` | Schema, English effect entries, Pokémon associations |
| `/move` | Power, accuracy, PP, damage class, type correctness |
| `/item` | Schema, cost validation, sprite URLs |
| `/berry` | Schema, growth time, natural gift type |

**50+ test cases across 5 modules.**

---

## Framework Architecture

```
pokeapi-test-framework/
├── config/
│   └── config.py          # Central config — base URLs, test data, timeouts
├── utils/
│   ├── api_client.py      # Reusable HTTP client (Requests wrapper)
│   └── validators.py      # Shared assertion helpers
├── tests/
│   ├── test_pokemon.py         # /pokemon endpoint (30+ tests)
│   ├── test_types.py           # /type endpoint
│   ├── test_abilities.py       # /ability endpoint
│   ├── test_moves.py           # /move endpoint
│   └── test_items_berries.py   # /item + /berry endpoints
├── reports/               # Auto-generated HTML test reports
├── conftest.py            # Shared Pytest fixtures (session-scoped client)
├── pytest.ini             # Pytest configuration
└── requirements.txt
```

**Design principles:**
- **Separation of concerns** — client, config, validators, and tests are fully decoupled
- **Session-scoped fixtures** — one API client per run, shared fixtures avoid redundant calls
- **Parametrized tests** — data-driven coverage across multiple inputs in one test definition
- **Readable assertions** — custom validator helpers make failures instantly understandable

---

## Getting Started

### Prerequisites
- Python 3.9+
- pip

### Installation

```bash
git clone https://github.com/sutarbhavesh/pokeapi-test-framework.git
cd pokeapi-test-framework
pip install -r requirements.txt
```

### Run All Tests

```bash
pytest
```

### Run With HTML Report

```bash
pytest --html=reports/report.html --self-contained-html
```

### Run Specific Module

```bash
pytest tests/test_pokemon.py -v
pytest tests/test_types.py -v
```

### Run By Marker

```bash
pytest -m smoke       # Quick sanity check
pytest -m regression  # Full suite
```

---

## Sample Output

```
tests/test_pokemon.py::TestPokemonByName::test_valid_pokemon_returns_200[pikachu] PASSED
tests/test_pokemon.py::TestPokemonByName::test_pikachu_id_is_25 PASSED
tests/test_pokemon.py::TestPokemonByName::test_pikachu_is_electric_type PASSED
tests/test_pokemon.py::TestPokemonById::test_id_and_name_lookup_return_same_data PASSED
tests/test_types.py::TestPokemonTypes::test_fire_is_weak_to_water PASSED
tests/test_types.py::TestPokemonTypes::test_electric_no_damage_to_ground PASSED
...
50 passed in 18.42s
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.9+ | Core language |
| Pytest | Test runner and parametrization |
| Requests | HTTP client |
| pytest-html | HTML test report generation |
| pytest-cov | Code coverage reporting |

---

## Author

**Bhavesh Sutar** — SDET / QA Automation Engineer  
[github.com/sutarbhavesh](https://github.com/sutarbhavesh) · [LinkedIn](https://linkedin.com/in/bhavesh-sutar-2ab32b14b)
