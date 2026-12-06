#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_code.py — Générateur aléatoire de codes d'accès SerziamTechnologie
Format : 6XXyXcsz2X6  (12 caractères exactement)
Chaque exécution produit des codes DIFFÉRENTS.

Usage :
    python3 gen_code.py
    python3 gen_code.py --count 10
    python3 gen_code.py --count 100 > codes.txt
"""

import secrets
import string
import argparse
import sys


def generate_code() -> str:
    """
    Génère un code aléatoire qui respecte STRICTEMENT :
        6 <a-z> <a-z> y <0-9> c s z 2 <A-Z> 6
    Longueur : 12 caractères.
    Exemple : 6kqy7csz2M6
    """
    low = string.ascii_lowercase
    up = string.ascii_uppercase
    digits = string.digits

    return (
        "6"
        + secrets.choice(low)      # a-z (aléatoire)
        + secrets.choice(low)      # a-z (aléatoire)
        + "y"                      # fixe
        + secrets.choice(digits)   # 0-9 (aléatoire)
        + "csz2"                   # fixe
        + secrets.choice(up)       # A-Z (aléatoire)
        + "6"                      # fixe
    )


def main():
    parser = argparse.ArgumentParser(
        description="Génère des codes d'accès aléatoires au format 6XXyXcsz2X6"
    )
    parser.add_argument(
        "--count", "-n", type=int, default=1,
        help="Nombre de codes à générer (défaut : 1)"
    )
    parser.add_argument(
        "--unique", "-u", action="store_true",
        help="Garantit que tous les codes générés sont distincts"
    )
    args = parser.parse_args()

    if args.count < 1:
        print("Erreur : --count doit être >= 1", file=sys.stderr)
        sys.exit(1)

    if args.unique:
        seen = set()
        attempts = 0
        max_attempts = args.count * 100
        while len(seen) < args.count and attempts < max_attempts:
            seen.add(generate_code())
            attempts += 1
        if len(seen) < args.count:
            print(
                "Attention : seulement " + str(len(seen))
                + " codes uniques générés sur " + str(args.count) + " demandés.",
                file=sys.stderr
            )
        for code in sorted(seen):
            print(code)
    else:
        for _ in range(args.count):
            print(generate_code())


if __name__ == "__main__":
    main()