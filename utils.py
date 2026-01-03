# utils.py
# Fonctions auxiliaires

def print_results(results, top=3):
    """
    Affiche les meilleurs résultats
    """
    print("\n===== MEILLEURS RÉSULTATS =====\n")

    for i, (key, text, score) in enumerate(results[:top], 1):
        print(f"[{i}] Clé : {key}")
        print(f"Score : {score}")
        print(f"Texte : {text}")
        print("-" * 40)
