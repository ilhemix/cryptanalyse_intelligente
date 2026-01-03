# main.py
# Point d'entrée du projet
# Orchestration complète de la cryptanalyse intelligente

from brute_force import generate_candidates
from scoring import load_dictionary, score_text
from utils import print_results


def main():
    print("=== OUTIL DE CRYPTANALYSE INTELLIGENTE ===\n")

    # Texte chiffré (exemple)
    ciphertext = input("Entrez le texte chiffré : ")

    # Chargement du dictionnaire
    dictionary = load_dictionary()

    # Étape 1 : Générer toutes les hypothèses
    candidates = generate_candidates(ciphertext)

    scored_results = []

    # Étape 2 : Analyse linguistique de chaque hypothèse
    for key, text in candidates:
        score = score_text(text, dictionary)
        scored_results.append((key, text, score))

    # Étape 3 : Décision automatique
    scored_results.sort(key=lambda x: x[2], reverse=True)

    # Étape 4 : Affichage lisible
    print_results(scored_results)


if __name__ == "__main__":
    main()
