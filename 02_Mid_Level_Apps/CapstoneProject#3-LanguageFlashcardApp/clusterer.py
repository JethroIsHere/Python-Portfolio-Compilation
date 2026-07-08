import random
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.cluster import KMeans
except ImportError:
    raise ImportError("scikit-learn not found: install with `pip install scikit-learn`")

class Clusterer:
    """
    Groups flashcards into thematic clusters using TF-IDF and K-Means.
    """
    def __init__(self, k: int = 5):
        self.k = k

    def fit(self, cards: list):
        texts = [c.french for c in cards]
        tfidf = TfidfVectorizer().fit_transform(texts)
        km = KMeans(n_clusters=min(self.k, len(cards)), random_state=42).fit(tfidf)
        for card, label in zip(cards, km.labels_):
            card.cluster = label

class BalancedClusterer:
    """
    Splits flashcards into k nearly-equal clusters at random (balanced decks).
    """
    def __init__(self, k: int = 5):
        self.k = k

    def fit(self, cards: list):
        n = len(cards)
        if n == 0:
            return
        k = min(self.k, n)
        base = n // k
        rem = n % k  # extra one for the first 'rem' clusters
        shuffled = cards.copy()
        random.shuffle(shuffled)
        idx = 0
        for cluster_id in range(k):
            count = base + (1 if cluster_id < rem else 0)
            for _ in range(count):
                shuffled[idx].cluster = cluster_id
                idx += 1
