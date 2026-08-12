# 🧠 Terminal Trivia Quiz

![Python](https://img.shields.io/badge/python-3.8+-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A small command-line trivia game written in Python, powered by the free
[Open Trivia Database](https://opentdb.com) API. Pick a category and
difficulty, answer some questions, get your score at the end.

## Demo

```
==========================================
        TERMINAL TRIVIA QUIZ
==========================================

Categories:
  1. General Knowledge
  2. Science & Nature
  3. Sports
  4. History
  5. Video Games
  6. Film
  0. Any category

Pick a category (number): 1
Difficulty — easy / medium / hard / any: medium
How many questions? (default 10): 5

Question 1/5  [medium · General Knowledge]
What is the capital of France?
  1. London
  2. Berlin
  3. Paris
  4. Madrid
Your answer (number): 3
✅ Correct!
...
==========================================
 You scored 4/5 (80%)
==========================================
Nice work! 👏
```

## Features
- Fetches fresh questions every run — no fixed question bank
- Choose a category, difficulty, and number of questions
- Answer choices are shuffled so the correct one isn't always in the same spot
- Score summary at the end
- No API key or sign-up required

## Getting started

### Prerequisites
- Python 3.8+
- pip

### Installation
```bash
git clone https://github.com/<your-username>/trivia-quiz-cli.git
cd trivia-quiz-cli
pip install -r requirements.txt
```

### Usage
```bash
python trivia_quiz.py
```

## Project structure
```
trivia-quiz-cli/
├── trivia_quiz.py     # game logic
├── requirements.txt   # dependencies
├── README.md
├── LICENSE
└── .gitignore
```

## Ideas to extend
This is deliberately simple so there's plenty of room to make it your own:
- Save high scores to a local JSON file and show a leaderboard
- Add a countdown timer per question
- Add `--category` / `--difficulty` command-line flags with `argparse`
- Track stats across categories over time
- Turn it into a GUI with `tkinter`, or a web app with `Flask`

## Notes
The Open Trivia DB API allows one request per 5 seconds per IP address —
plenty for normal play, just don't script rapid-fire requests against it.

## Credits
Questions provided by the [Open Trivia Database](https://opentdb.com).

## License
MIT — see [LICENSE](LICENSE) for details.
