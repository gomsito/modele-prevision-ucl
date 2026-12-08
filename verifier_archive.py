"""Vérifie que le passé de l'archive n'a pas été réécrit entre deux versions git.

Usage : python3 verifier_archive.py [commit_de_référence]   (défaut : HEAD~1)

Règles :
- aucune prévision déjà archivée ne disparaît ;
- seul `resultat_90min` peut changer sur une ligne existante, et seulement pour passer de vide à rempli ;
- une nouvelle prévision porte une heure antérieure au coup d'envoi.
Aucune dépendance hors stdlib.
"""

import csv
import io
import subprocess
import sys
from datetime import datetime
from pathlib import Path

CHEMIN = "data/archive_previsions.csv"
CLE = "identifiant_match"
RESULTAT = "resultat_90min"
ICI = Path(__file__).parent


def lire(texte):
    return {r[CLE]: r for r in csv.DictReader(io.StringIO(texte))}


def version(commit):
    p = subprocess.run(["git", "show", f"{commit}:{CHEMIN}"], cwd=ICI, capture_output=True, text=True)
    return p.stdout if p.returncode == 0 else None


def date(texte):
    return datetime.fromisoformat(texte.strip().replace(" ", "T").replace("Z", "+00:00")).replace(tzinfo=None)


def controler(avant, apres):
    erreurs = []
    for cle, a in avant.items():
        b = apres.get(cle)
        if b is None:
            erreurs.append(f"{cle} : prévision supprimée")
            continue
        for col, val in a.items():
            if b.get(col) == val:
                continue
            if col == RESULTAT and not (val or "").strip():
                continue
            erreurs.append(f"{cle} : {col} modifié ({val!r} → {b.get(col)!r})")
    for cle in apres.keys() - avant.keys():
        r = apres[cle]
        try:
            if date(r["heure_prevision"]) >= date(r["coup_envoi"]):
                erreurs.append(f"{cle} : prévision datée après le coup d'envoi")
        except (ValueError, KeyError) as e:
            erreurs.append(f"{cle} : date illisible ({e})")
    return erreurs


def main():
    commit = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].strip("0") else "HEAD~1"
    ancien = version(commit)
    if ancien is None:
        print(f"Pas d'archive dans {commit} : rien à comparer.")
        return
    avant = lire(ancien)
    apres = lire((ICI / CHEMIN).read_text(encoding="utf-8"))
    erreurs = controler(avant, apres)
    if erreurs:
        print("\n".join(erreurs))
        sys.exit(f"{len(erreurs)} anomalie(s) dans l'archive par rapport à {commit}")
    print(f"Archive intègre : {len(avant)} prévisions inchangées, {len(apres) - len(avant)} nouvelle(s).")


if __name__ == "__main__":
    main()
