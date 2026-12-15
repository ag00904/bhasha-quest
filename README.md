# Bhasha Quest

A Duolingo-style game for learning **Kannada (ಕನ್ನಡ)** and **Telugu (తెలుగు)** from English or Hindi. Switch courses from the chip in the header. Each course keeps its own progress, tests and daily quiz. It's a single `index.html` with no build step and no server.

## What's inside
- **17 units, 37 lessons, 15 unit tests, about 200 items**: vowels → consonants → vowel signs (ಗುಣಿತಾಕ್ಷರ) → double letters (ಒತ್ತಕ್ಷರ) → greetings, digits, counting, pronouns, family, food, colours, verbs, questions and directions, days → real sentences
- **Learn, then get quizzed** (like chess.com openings): each lesson starts with study cards and then gives you a quiz on those same items
- Quiz types: meaning or sound pick, pick the Kannada, listening, match pairs, build a word from letters, arrange a sentence
- Hearts, XP, levels, daily goal, streak, and a "% of Kannada learned" figure based on how well you know each item
- **Daily quiz**: a new quiz arrives every day, built from everything you've learned. About 60% of it is your weakest items, judged by mistakes, low strength, and how long since you last saw them. The rest is recent items plus a few older ones to keep them fresh. How hard it is (Gentle, Balanced or Challenge, 8 to 12 questions) depends on your overall accuracy. It has its own streak, a 7-day history and a "practise these next" list.
- **Unit tests**: you need 80% to unlock the next unit
- Practice: smart review of your weakest items, a 60-second speed round, and a listening drill
- A script chart where each letter is coloured by how well you know it
- Base language switch: English or हिंदी (Hindi mode shows pronunciation in Devanagari)

Progress is always saved in your browser's localStorage. Optional **Sign in with Google** (Firebase) syncs it across devices, with owner-only database rules. See [SETUP-LOGIN.md](SETUP-LOGIN.md) for setup and the security model.

## Audio
Where available, the app plays **native-speaker recordings** from Lingua Libre / Wikimedia Commons (see [audio/CREDITS.md](audio/CREDITS.md), CC BY-SA 4.0). These are built by `.github/workflows/audio-build.yml`, and coverage is listed in [audio/COVERAGE.md](audio/COVERAGE.md). Items without a recording fall back to the device voice.

The app uses your device's text-to-speech. If a Kannada voice is installed it uses that. Otherwise it uses a Hindi voice to read the Devanagari spelling. On Android you can install Google Text-to-speech and add Kannada.

## Run
Open `index.html` in a browser, or enable GitHub Pages (Settings → Pages → Deploy from branch → `main` / root).

## Adding a language
Course data lives in the `KN` and `TE` arrays, which are registered in `COURSES` along with the script's letter-splitting regex. Each line is `native|latin|devanagari|english|hindi`. A new course is another array in the same format.
