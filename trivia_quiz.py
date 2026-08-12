"""
Terminal Trivia Quiz
=====================
A small command-line trivia game powered by the free Open Trivia
Database API (https://opentdb.com). No API key required.

Run it with:
    python trivia_quiz.py
"""

import html
import random
import sys

import requests

API_URL = "https://opentdb.com/api.php"

# A handful of popular categories. Full list: https://opentdb.com/api_config.php
CATEGORIES = {
    "1": ("General Knowledge", 9),
    "2": ("Science & Nature", 17),
    "3": ("Sports", 21),
    "4": ("History", 23),
    "5": ("Video Games", 15),
    "6": ("Film", 11),
}


def get_questions(amount=10, category=None, difficulty=None):
    """Fetch questions from the Open Trivia DB API."""
    params = {"amount": amount, "type": "multiple"}
    if category:
        params["category"] = category
    if difficulty:
        params["difficulty"] = difficulty

    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    # response_code: 0 = success, 1 = not enough questions for that
    # combination of category/difficulty/amount, 2 = invalid parameter.
    if data["response_code"] == 1:
        raise RuntimeError(
            "Not enough questions exist for that combination — try a "
            "smaller amount, a different category, or 'any' difficulty."
        )
    if data["response_code"] != 0:
        raise RuntimeError("Couldn't fetch questions. Please try again.")

    return data["results"]


def choose_category():
    print("\nCategories:")
    for key, (name, _) in CATEGORIES.items():
        print(f"  {key}. {name}")
    print("  0. Any category")

    choice = input("\nPick a category (number): ").strip()
    if choice in CATEGORIES:
        return CATEGORIES[choice][1]
    return None


def choose_difficulty():
    choice = input("Difficulty — easy / medium / hard / any: ").strip().lower()
    if choice in ("easy", "medium", "hard"):
        return choice
    return None


def choose_amount():
    raw = input("How many questions? (default 10): ").strip()
    if not raw:
        return 10
    try:
        amount = int(raw)
        return max(1, min(amount, 50))  # API allows 1-50
    except ValueError:
        return 10


def run_quiz(questions):
    score = 0
    total = len(questions)

    for i, q in enumerate(questions, start=1):
        question_text = html.unescape(q["question"])
        correct_answer = html.unescape(q["correct_answer"])
        answers = [html.unescape(a) for a in q["incorrect_answers"]] + [correct_answer]
        random.shuffle(answers)

        print(f"\nQuestion {i}/{total}  [{q['difficulty']} · {html.unescape(q['category'])}]")
        print(question_text)
        for idx, ans in enumerate(answers, start=1):
            print(f"  {idx}. {ans}")

        selected = None
        raw_pick = input("Your answer (number): ").strip()
        if raw_pick.isdigit() and 1 <= int(raw_pick) <= len(answers):
            selected = answers[int(raw_pick) - 1]

        if selected == correct_answer:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Nope — the correct answer was: {correct_answer}")

    return score, total


def main():
    print("=" * 42)
    print("        TERMINAL TRIVIA QUIZ")
    print("=" * 42)

    category = choose_category()
    difficulty = choose_difficulty()
    amount = choose_amount()

    try:
        questions = get_questions(amount=amount, category=category, difficulty=difficulty)
    except (requests.RequestException, RuntimeError) as err:
        print(f"\nError: {err}")
        sys.exit(1)

    score, total = run_quiz(questions)

    print("\n" + "=" * 42)
    print(f" You scored {score}/{total} ({score / total:.0%})")
    print("=" * 42)

    if score == total:
        print("Perfect score! 🎉")
    elif score >= total * 0.7:
        print("Nice work! 👏")
    else:
        print("Good try — play again to improve!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nThanks for playing — see you next time!")
        sys.exit(0)
