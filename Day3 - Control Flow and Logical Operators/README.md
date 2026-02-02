# Day 3 — Treasure Island (`treasure_art.py`, `treasure_island.py`)

A fun text-adventure game to practice:
- importing from another file (modules)
- functions and return values
- control flow (`if/elif/else`)
- string handling (`.lower()`)

## What it does
- Prints an ASCII treasure map/icon from `treasure_art.py`
- Runs a simple “choose your path” adventure in `treasure_island.py`
- Your choices decide whether you win or hit a game-over ending

## Run it
From the Day 3 folder:

```bash
python treasure_island.py
```

## Gameplay (high level)
You’ll make 3 decisions:
1. Crossroad: left/right
2. Lake: wait/swim
3. Doors: red/yellow/blue

Pick correctly and you win!

## Ideas to improve (optional)
- Add input validation loops (keep asking until a valid choice is given)
- Add more story branches and endings
- Convert prints into reusable functions for cleaner structure
- Track “lives” or inventory
- Add tests for decision functions (later days)

## Files
- `treasure_art.py` — stores the ASCII art
- `treasure_island.py` — main game logic
- `README.md`
