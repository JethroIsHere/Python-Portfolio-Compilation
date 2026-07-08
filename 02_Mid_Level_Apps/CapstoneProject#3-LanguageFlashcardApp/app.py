import os
from pathlib import Path
import pandas as pd
from models import Flashcard
from gui import FlashcardUI

# Data files
DATA_DIR      = Path("./data")
DATA_MODIFIED = DATA_DIR / "words_to_learn.csv"
DATA_DEFAULT  = DATA_DIR / "french_words.csv"

def load_cards(path: Path) -> list[Flashcard]:
    try:
        df = pd.read_csv(path)
    except (FileNotFoundError, pd.errors.ParserError) as e:
        print(f"Error loading CSV: {e}")
        return []
    cards = []
    for _, row in df.iterrows():
        next_rev = row.get("next_review", None)
        if pd.notna(next_rev):
            next_rev = pd.to_datetime(next_rev).date()
        cards.append(Flashcard(
            row["French"],
            row["English"],
            int(row.get("reps",    row.get("repetitions", 0))),
            int(row.get("interval", 0)),
            float(row.get("ease",    2.5)),
            next_rev
        ))
    return cards

def save_cards(path: Path, cards: list[Flashcard]) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    data = [{
        "French":      c.french,
        "English":     c.english,
        "repetitions": c.reps,
        "interval":    c.interval,
        "ease":        c.ease,
        "next_review": c.next_review
    } for c in cards]
    pd.DataFrame(data).to_csv(path, index=False)
    print(f"Progress saved to {path}")

if __name__ == "__main__":
    # always load the full french_words.csv instead of words_to_learn.csv
    src = DATA_DEFAULT
    cards = load_cards(src)
    if not cards:
        print("No flashcards to load—please check your CSV files.")
        exit(1)
    ui = FlashcardUI(cards)
    try:
        ui.run()
    finally:
        save_cards(DATA_MODIFIED, cards)

