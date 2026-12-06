#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_code.py — OUTIL ÉDITEUR (confidentiel)
Génère un code d'accès conforme au motif strict 6XXyXcsz@2X6
et calcule sa signature HMAC-SHA256.

Usage :
    python3 gen_code.py
    python3 gen_code.py --count 5
"""

import hmac
import hashlib
import secrets
import string
import argparse
import sys


# ⚠️ DOIT ÊTRE IDENTIQUE à ACCESS_SECRET dans stch.py
SECRET = "CHANGE_ME_SECRET_HMAC_2026_stch_asterisk"


def signature(code_pattern: str) -> str:
    """HMAC-SHA256 du motif, tronqué à 16 hex majuscules."""
    msg = ("STCH-PATTERN|" + code_pattern).encode("utf-8")
    return hmac.new(
        SECRET.encode("utf-8"), msg, hashlib.sha256
    ).hexdigest()[:16].upper()


def generate_code() -> str:
    """
    Génère un code qui respecte STRICTEMENT :
        6 <a-z> <a-z> y <0-9> c s z @ 2 <A-Z> 6
    puis ajoute la signature : -XXXX-XXXX-XXXX-XXXX
    """
    low = string.ascii_lowercase
    up = string.ascii_uppercase
    digits = string.digits

    pattern = (
        "6"
        + secrets.choice(low)
        + secrets.choice(low)
        + "y"
        + secrets.choice(digits)
        + "csz@2"
        + secrets.choice(up)
        + "6"
    )
    sig = signature(pattern)
    sig_grouped = "-".join(sig[i:i+4] for i in range(0, 16, 4))
    return pattern + "-" + sig_grouped


def main():
    parser = argparse.ArgumentParser(
        description="Génère des codes d'accès SerziamTechnologie"
    )
    parser.add_argument(
        "--count", "-n", type=int, default=1,
        help="Nombre de codes à générer (défaut : 1)"
    )
    args = parser.parse_args()

    if args.count < 1:
        print("Erreur : --count doit être >= 1", file=sys.stderr)
        sys.exit(1)

    for _ in range(args.count):
        print(generate_code())


if __name__ == "__main__":
    main()