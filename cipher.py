# cipher.py
# Implémentation du chiffrement de César
# Base technique obligatoire avant toute cryptanalyse

def caesar_encrypt(plaintext, key):
    """
    Chiffre un texte avec le chiffre de César
    plaintext : texte clair
    key : décalage (0 à 25)
    """
    result = ""

    for char in plaintext:
        if char.isalpha():  # Si c'est une lettre
            base = ord('A') if char.isupper() else ord('a')
            # Décalage circulaire
            result += chr((ord(char) - base + key) % 26 + base)
        else:
            result += char  # On garde les espaces et ponctuations

    return result


def caesar_decrypt(ciphertext, key):
    """
    Déchiffrement = chiffrement avec -key
    """
    return caesar_encrypt(ciphertext, -key)
