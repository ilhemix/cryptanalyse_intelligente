# scoring.py
# Analyse linguistique automatique
# C'est ici que le programme "raisonne"

import re


def load_dictionary(path="data/english_words.txt"):
    """
    Charge un mini dictionnaire de mots anglais
    """
    with open(path, "r") as f:
        return set(word.strip().lower() for word in f)


ENGLISH_STOPWORDS = {
    "the", "and", "is", "to", "of", "in", "that", "it", "for", "on"
}


def score_text(text, dictionary):
    """
    Donne un score linguistique à un texte
    Plus le score est élevé, plus le texte est crédible
    """
    score = 0

    # Nettoyage du texte
    words = re.findall(r"[a-zA-Z]+", text.lower())

    for word in words:
        # Mot présent dans le dictionnaire
        if word in dictionary:
            score += 2

        # Mot très fréquent (stopword)
        if word in ENGLISH_STOPWORDS:
            score += 3

    # Bonus si le texte contient des espaces (phrases réelles)
    score += text.count(" ")

    return score
