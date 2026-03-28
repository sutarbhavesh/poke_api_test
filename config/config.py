BASE_URL = "https://pokeapi.co/api/v2"

ENDPOINTS = {
    "pokemon":       f"{BASE_URL}/pokemon",
    "ability":       f"{BASE_URL}/ability",
    "type":          f"{BASE_URL}/type",
    "move":          f"{BASE_URL}/move",
    "item":          f"{BASE_URL}/item",
    "generation":    f"{BASE_URL}/generation",
    "berry":         f"{BASE_URL}/berry",
    "location":      f"{BASE_URL}/location",
}

TIMEOUT = 10  # seconds

# Sample test data
VALID_POKEMON   = ["pikachu", "charizard", "mewtwo", "bulbasaur", "eevee"]
INVALID_POKEMON = ["notapokemon", "fakemon123", "???"]
VALID_IDS       = [1, 25, 150]   # bulbasaur, pikachu, mewtwo
INVALID_IDS     = [-1, 0, 999999]

VALID_TYPES     = ["fire", "water", "grass", "electric", "psychic"]
VALID_ABILITIES = ["overgrow", "blaze", "torrent", "static"]
VALID_MOVES     = ["tackle", "thunderbolt", "flamethrower"]
VALID_ITEMS     = ["poke-ball", "master-ball", "potion"]
VALID_BERRIES   = ["cheri", "oran", "sitrus"]
