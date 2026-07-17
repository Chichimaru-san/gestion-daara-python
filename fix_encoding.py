"""
Corrige l'encodage des fichiers du projet (cp1252 -> utf-8).
A lancer une seule fois depuis la racine du projet, avec Spyder ou en console :

    python fix_encoding.py

Il scanne tous les .html et .py sous app/, détecte ceux qui ne sont pas
déjà en UTF-8 valide, et les réenregistre proprement en UTF-8.
"""

import pathlib

RACINE = pathlib.Path("app")  # adapte si besoin (ex: pathlib.Path("."))
EXTENSIONS = {".html", ".py", ".css"}

corriges = []
deja_ok = []
echecs = []

for fichier in RACINE.rglob("*"):
    if fichier.suffix not in EXTENSIONS or not fichier.is_file():
        continue

    brut = fichier.read_bytes()

    try:
        brut.decode("utf-8")
        deja_ok.append(fichier)
        continue
    except UnicodeDecodeError:
        pass

    try:
        texte = brut.decode("cp1252")
        fichier.write_text(texte, encoding="utf-8")
        corriges.append(fichier)
    except UnicodeDecodeError:
        echecs.append(fichier)

print(f"\n✔ Déjà en UTF-8 : {len(deja_ok)} fichier(s)")
print(f"🔧 Corrigés (cp1252 -> utf-8) : {len(corriges)} fichier(s)")
for f in corriges:
    print(f"   - {f}")

if echecs:
    print(f"\n⚠ Impossible à corriger automatiquement : {len(echecs)} fichier(s)")
    for f in echecs:
        print(f"   - {f}")
    print("Pour ceux-ci, ouvre-les dans Spyder, sélectionne tout,")
    print("copie le texte, crée un nouveau fichier vide, colle, sauvegarde.")
