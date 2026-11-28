# Monicka

An international, self-hosted, three-round social guessing game for two teams. Monicka runs in a browser and renders its cards directly from JSON. The initial collection contains 250 original clues across five modular packs, spanning popular culture, history, science, technology, nature and everyday life.

## Gameplay

Pass a phone or tablet between clue-givers. Teams alternate 60-second turns. The same 45 cards are reused across three rounds:

1. **Description:** use words, sounds or gestures, but not the card's name or any part of it. Skip the card if you say part of its name.
2. **One word:** give a single word, repeatable as often as needed. No gestures or sounds.
3. **Charades:** no words; gestures and sound effects are allowed.

Correct guesses earn the points printed on the card (1–5). Skipped cards return to the deck. Review and adjust scores at the end of a turn. The team with the highest combined score wins.

## Features

- 45-card standard games and 15-card practice games.
- Two-team scoreboard with round splits and manual score adjustments.
- Dynamic, category-coloured cards and turn-end review.
- Non-overlapping standard decks until the remaining pool is insufficient; practice does not consume that pool.
- Browser-local persistence, with the used-pool session expiring after two hours.
- No accounts, application server, database, or third-party JavaScript dependencies.

## Server prerequisites

Any static HTTP/HTTPS server (Apache, nginx or equivalent) and a modern browser with JavaScript enabled. Python 3 is required only to rebuild the deck; Node.js is required only for automated gameplay tests. No npm dependencies are needed.

## Installation

Serve `index.html` and `cardlist.json` in the same directory. Both must be accessible over HTTP or HTTPS. For a local installation, from the project directory run:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000/ in a browser. For production, copy those two files into your static web root or a subdirectory and enable HTTPS on your web server. Opening the HTML directly as a file may prevent JSON loading.

## Card pack architecture

The source deck is maintained in `packs/`. Each JSON file contains exactly 50 cards with a unique pack ID. `build.py` combines them into the flat `cardlist.json` consumed by the application. The five supplied packs cover general knowledge, international culture, curiosities, cinema, and the historical bookends 1880–1899 and 2000–2010.

## Creating additional card packs

Add a UTF-8 JSON file to `packs/`, using the next available pack and card IDs. Keep existing IDs stable, because saved games use them. Write original clues, use a consistent category and assign 1–5 points according to expected difficulty. The editorial scope for historical and cultural topics is 1880–2010; timeless topics are welcome. Prefer international references and witty, non-explicit humour.

## JSON schema

Each pack has a numeric schema version of 1, a unique string pack ID, a descriptive title and an array of exactly 50 cards. Each card has five fields: unique string `id`, `name`, `category`, integer `points` (1–5), and `summary`.

```json
{
  "schema_version": 1,
  "pack_id": "006",
  "title": "Example pack",
  "cards": [
    {
      "id": "251",
      "name": "Example subject",
      "category": "Everyday Life",
      "points": 2,
      "summary": "An original clue goes here."
    }
  ]
}
```

The example is abbreviated: a real pack must contain 50 entries. Categories not in the frontend palette render in a neutral colour.

## Building and testing

```sh
python3 build.py
node test.cjs
```

The compiler validates pack size, schema version, unique IDs and names, required fields and point ranges. The test exercises JSON startup, normal and practice deals, dynamic rendering, scoring, skips and turn tallying using a simulated DOM. Real-device visual testing is still recommended.

## Licensing

Original software and card descriptions are licensed under [GNU GPL version 3 only](LICENSE). See [COPYRIGHT.md](COPYRIGHT.md) for scope and third-party rights. Monicka is an independent implementation of traditional three-round guessing-game mechanics.

## Updates

Back up your deployment and customised packs. Obtain the latest project files, retain your custom packs without duplicating IDs, rebuild `cardlist.json` and run the tests. Deploy the current `index.html` and compiled deck together. Refresh browsers and verify a new game. Keep existing card IDs stable to preserve compatible saved games.
