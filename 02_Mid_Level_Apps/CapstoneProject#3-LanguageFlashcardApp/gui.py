import tkinter as tk
from tkinter import messagebox
import random, time, pandas as pd
from models import Flashcard
from scheduler import SM2Scheduler, levenshtein
from clusterer import BalancedClusterer as Clusterer

class FlashcardUI:
    def __init__(self, cards: list):
        self.cards = [c for c in cards if c.is_due()]
        self.scheduler = SM2Scheduler()
        self.clusterer = Clusterer()
        self.clusterer.fit(self.cards)
        self.clusters = sorted({c.cluster for c in self.cards})
        self._build_ui()
        self.deck_var.set(str(self.clusters[0]))
        self._choose_deck(self.clusters[0])

    def _build_ui(self) -> None:
        self.window = tk.Tk()
        self.window.title("Language Flashcard App")
        self.window.config(padx=20, pady=20)

        # Deck selector
        self.deck_var = tk.StringVar(self.window)
        tk.OptionMenu(
            self.window,
            self.deck_var,
            *map(str, self.clusters),
            command=lambda val: self._choose_deck(int(val))
        ).grid(row=0, column=0, columnspan=2, sticky="ew")

        # Load & subsample background
        try:
            orig = tk.PhotoImage(file="./images/card_back.png")
            self.card_bg = orig.subsample(2, 2)
        except tk.TclError as e:
            messagebox.showerror("Error", f"Background image load failed: {e}")
            self.window.quit()
            return

        # Canvas
        self.canvas = tk.Canvas(
            self.window,
            width=self.card_bg.width(),
            height=self.card_bg.height(),
            highlightthickness=0
        )
        self.canvas.grid(row=1, column=0, columnspan=2)
        self.canvas.create_image(
            self.card_bg.width() / 2,
            self.card_bg.height() / 2,
            image=self.card_bg,
            tag="card_bg"
        )
        self.canvas.create_text(
            self.card_bg.width() / 2,
            50,
            text="French",
            font=("Arial", 24, "italic"),
            fill="white",
            tag="card_title"
        )
        self.canvas.create_text(
            self.card_bg.width() / 2,
            self.card_bg.height() / 2,
            text="",
            font=("Arial", 32, "bold"),
            fill="white",
            tag="card_text"
        )

        # Entry & buttons
        self.entry = tk.Entry(self.window, width=30, font=("Arial", 18))
        self.entry.grid(row=2, column=0, columnspan=2, pady=10, sticky="ew")
        tk.Button(self.window, text="Check", command=self._on_check).grid(row=3, column=0, sticky="ew")
        tk.Button(self.window, text="Skip",  command=self._on_skip).grid(row=3, column=1, sticky="ew")

    def _choose_deck(self, cluster: int) -> None:
        self.current_deck = [c for c in self.cards if c.cluster == cluster]
        random.shuffle(self.current_deck)
        self.current_index = 0
        self._show_card()

    def _show_card(self) -> None:
        if self.current_index >= len(self.current_deck):
            messagebox.showinfo("Done", "End of deck!")
            self.window.quit()
            return
        card = self.current_deck[self.current_index]
        self.canvas.itemconfig("card_text", text=card.french)
        self.canvas.itemconfig("card_title", text="French")
        self.entry.delete(0, tk.END)
        self.entry.focus_set()
        self.flip_time = time.time()

    def _on_check(self) -> None:
        rt = time.time() - self.flip_time
        card = self.current_deck[self.current_index]
        user = self.entry.get().strip().lower()
        correct = card.english.strip().lower()
        dist = levenshtein(user, correct)

        if dist <= 2 or (len(correct) - dist) / max(len(correct),1) >= 0.8:
            if rt <= 3:
                q = 5
            elif rt <= 6:
                q = 4
            else:
                q = 3
            messagebox.showinfo("Result", f"✅ Correct! ({correct})")
        else:
            q = 2
            messagebox.showinfo("Result", f"❌ Incorrect! (Answer: {correct})")

        self.scheduler.update(card, q)
        self._save_progress()
        self.current_index += 1
        self._show_card()

    def _on_skip(self) -> None:
        self.current_index += 1
        self._show_card()

    def _save_progress(self) -> None:
        df = pd.DataFrame([{
            "French": c.french,
            "English": c.english,
            "repetitions": c.reps,
            "interval": c.interval,
            "ease": c.ease,
            "next_review": c.next_review
        } for c in self.cards])
        df.to_csv("./data/words_to_learn.csv", index=False)

    def run(self) -> None:
        try:
            self.window.mainloop()
        finally:
            self._save_progress()
