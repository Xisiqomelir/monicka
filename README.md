# Monicka

An international, self-hosted, three-round social guessing game for two teams. Monicka runs in a browser and renders its cards directly from JSON. The initial collection contains 250 original clues across five modular packs, spanning popular culture, history, science, technology, nature and everyday life.

## Origins and acknowledgements

Monicka is an unofficial, independently developed browser implementation inspired by [Monikers](https://www.cmyk.games/products/monikers), the party game created by **Alex Hague and Justin Vickers**, itself based on the traditional guessing game Celebrities. We gratefully acknowledge Hague and Vickers for their design and for making the original print-and-play game available under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/).

- Original game and designers: [CMYK — Monikers](https://www.cmyk.games/products/monikers).
- Original print-and-play edition: [Monikers Print and Play PDF, shared by Alex Hague on BoardGameGeek](https://boardgamegeek.com/filepage/109438/monikers-print-and-play-pdf).
- Original licence: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) ([legal code](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode)).

Web implementation by Bishmer J. Sekaran with ChatGPT assistance, 2026. Changes from the original game include a mobile pass-the-phone interface, automatic timing and scoring, practice mode, local game persistence, non-overlapping card selection, and an independently written international deck with JSON-based card rendering. The earlier commercial card images have been removed and replaced with original text cards. The project is named Monicka, not Monikers; it is not affiliated with or endorsed by the original designers or publisher. The original name is used here solely for attribution and identification.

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

The independently authored software and original card descriptions are licensed under [GNU GPL version 3 only](LICENSE), to the extent that the project author holds the relevant rights. See [COPYRIGHT.md](COPYRIGHT.md). This licence does not extend to protected third-party material or purport to relicense the original Monikers game.

Any protected material derived from the original Monikers print-and-play edition remains subject to **CC BY-NC-SA 4.0**: retain appropriate attribution and licence links, identify modifications, use such material only for noncommercial purposes, and distribute adaptations of that material under the same licence (or a permitted compatible licence). Do not use the name Monikers as the name of an adaptation. Obtain separate permission from the relevant rights holders for commercial use of their protected material. Monicka is intended as a noncommercial fan project; no commercial rights to Monikers are granted here.

GPLv3 and CC BY-NC-SA 4.0 are not compatible licences for a single copyright adaptation. The GPL applies only to independently authored material, not to adaptations of protected Monikers content. Traditional game mechanics are not claimed as proprietary. See Creative Commons' [compatible licences list](https://creativecommons.org/compatible-licenses/). No restriction on independently authored GPL-covered code is added by this acknowledgement. Anyone distributing a modified version must respect the applicable licences and keep separately licensed materials distinct.

## Updates

Back up your deployment and customised packs. Obtain the latest project files, retain your custom packs without duplicating IDs, rebuild `cardlist.json` and run the tests. Deploy the current `index.html` and compiled deck together. Refresh browsers and verify a new game. Keep existing card IDs stable to preserve compatible saved games.
