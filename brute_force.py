# brute_force.py
# Test de toutes les clés possibles (force brute intelligente)

from cipher import caesar_decrypt


def generate_candidates(ciphertext):
    """
    Génère toutes les hypothèses de déchiffrement
    Retourne une liste de tuples (clé, texte_déchiffré)
    """
    candidates = []

    for key in range(26):  # César → 26 clés possibles
        decrypted = caesar_decrypt(ciphertext, key)
        candidates.append((key, decrypted))

    return candidates
