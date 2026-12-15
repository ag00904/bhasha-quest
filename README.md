# Bhasha Quest

A Duolingo-style game for learning Kannada (ಕನ್ನಡ) from English or Hindi. It's a single `index.html` with no build step and no server.

## What's inside
- **17 units, 37 lessons, 15 unit tests, about 200 items**: vowels → consonants → vowel signs (ಗುಣಿತಾಕ್ಷರ) → double letters (ಒತ್ತಕ್ಷರ) → greetings, digits, counting, pronouns, family, food, colours, verbs, questions and directions, days → real sentences
- **Learn, then get quizzed** (like chess.com openings): each lesson starts with study cards and then gives you a quiz on those same items
- Quiz types: meaning or sound pick, pick the Kannada, listening, match pairs, build a word from letters, arrange a sentence
- Hearts, XP, levels, daily goal, streak, and a "% of Kannada learned" figure based on how well you know each item
- **Unit tests**: you need 80% to unlock the next unit
- Practice: smart review of your weakest items, a 60-second speed round, and a listening drill
- A script chart where each letter is coloured by how well you know it
- Base language switch: English or हिंदी (Hindi mode shows pronunciation in Devanagari)

Progress is saved in your browser's localStorage.

## Audio
The app uses your device's text-to-speech. If a Kannada voice is installed it uses that. Otherwise it uses a Hindi voice to read the Devanagari spelling. On Android you can install Google Text-to-speech and add Kannada.

## Run
Open `index.html` in a browser, or enable GitHub Pages (Settings → Pages → Deploy from branch → `main` / root).

## Adding a language
Course data lives in the `UNITS` array at the top of the script. Each line is `native|latin|devanagari|english|hindi`. A new course is another array in the same format.
