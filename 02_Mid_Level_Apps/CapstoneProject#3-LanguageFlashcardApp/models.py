from datetime import date

class Flashcard:
    """
    Represents a single flashcard with SM-2 scheduling metadata.
    """
    def __init__(
        self,
        french: str,
        english: str,
        reps: int = 0,
        interval: int = 0,
        ease: float = 2.5,
        next_review: date = None
    ):
        self.french = french
        self.english = english
        self.reps = reps
        self.interval = interval
        self.ease = ease
        self.next_review = next_review if next_review is not None else date.today()

    def is_due(self) -> bool:
        return self.next_review <= date.today()
