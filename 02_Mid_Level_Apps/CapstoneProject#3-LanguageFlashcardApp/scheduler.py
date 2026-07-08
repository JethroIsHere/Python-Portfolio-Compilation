from datetime import date, timedelta

def levenshtein(s1: str, s2: str) -> int:
    """
    Computes the Levenshtein edit distance between two strings.
    """
    if len(s1) < len(s2):
        return levenshtein(s2, s1)
    if not s2:
        return len(s1)
    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current.append(min(insertions, deletions, substitutions))
        previous_row = current
    return previous_row[-1]

class SM2Scheduler:
    """
    Implements the SM-2 spaced-repetition algorithm.
    """
    def update(self, card, quality: int):
        # quality: 0-5 (5 = perfect recall, <3 = failure)
        if quality < 3:
            card.reps = 0
            card.interval = 1
        else:
            card.reps += 1
            if card.reps == 1:
                card.interval = 1
            elif card.reps == 2:
                card.interval = 6
            else:
                card.interval = round(card.interval * card.ease)
            card.ease = max(
                1.3,
                card.ease + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
            )
        card.next_review = date.today() + timedelta(days=card.interval)
        return card
