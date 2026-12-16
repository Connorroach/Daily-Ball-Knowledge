# Ball Knowledge

Daily sports chain trivia for football, basketball, baseball and hockey. Name a player, the computer names something about them, name someone else who fits, and keep going until the computer runs out of things to ask.

## What's here
- `index.html`: the whole game (HTML, CSS and JavaScript in one file)
- `data/*.json`: player and category data for each sport

It's a static site: any static host (Vercel, Netlify, GitHub Pages) can serve it as is. No build step.

## Still to do on the real website
- Player rankings ("% of players you beat") need a backend such as Supabase.
- Online multiplayer rooms need a realtime backend (Supabase Realtime works).
- The $5 unlimited unlock needs a Stripe Payment Link (`PAY_URL` in `index.html`) and a way to remember who paid.

## Rebuilding the data
`scripts/` holds the Python scripts that build `data/*.json` from public sources (nflverse, sportsdataverse, Basketball-Reference datasets, the Lahman database, cfbfastR college rosters, and the Heisman.com finalist list in `finalists.txt`). They expect the raw downloads under `/root/data/`; paths are at the top of each script.
