# Jeu de dames en Python

TP 3 de programmation avancée en Python — ENSAM Casablanca.

Jeu de dames à deux joueurs dans le terminal, sur un plateau de 10 × 10. Le programme vérifie les coups, impose les prises, gère la promotion des pions et détermine le gagnant. Une partie peut être sauvegardée et rechargée en JSON depuis l’API Python.

## Installation sous Windows

Prérequis : Python 3.10 ou plus récent et Git. Dans PowerShell :

~~~powershell
git clone https://github.com/Marwa-Maqsoudi/Jeu-de-dames.git
cd Jeu-de-dames
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
~~~

Les commandes appellent directement le Python de l’environnement virtuel. Si l’environnement est déjà activé, tu peux utiliser `python`.

## Jouer

~~~powershell
.\.venv\Scripts\python.exe main.py
~~~

À chaque tour, saisis la case de départ et la case d’arrivée. Le programme accepte les formats `d4 c5`, `d4-c5` et `c5xe7`. Il valide le coup d’après la position réelle du plateau. Tape `quitter` pour abandonner la partie.

Voici trois coups possibles depuis la position initiale :

| Tour | Saisie | Résultat |
| --- | --- | --- |
| Blanc | `d4 c5` | Le pion blanc avance. |
| Noir | `e7 d6` | Le pion noir avance. |
| Blanc | `c5xe7` | Le pion blanc prend le pion noir sur `d6`. |

Un coup refusé affiche la raison et laisse la main au même joueur.

## Règles implémentées

- Les colonnes vont de `a` à `j` et les lignes de `1` à `10`. Seules les cases noires sont jouables, dont `a1`.
- Chaque joueur commence avec 20 pions. Les blancs occupent les lignes 1 à 4, les noirs les lignes 7 à 10. Les blancs jouent en premier.
- Un pion avance d’une case libre en diagonale vers l’avant. Il prend en sautant par-dessus une pièce adverse voisine, en avant ou en arrière, si la case derrière est libre.
- Une dame parcourt une diagonale libre sur plusieurs cases. Pour prendre, elle saute la première pièce adverse rencontrée et peut atterrir sur une case libre derrière elle, jusqu’au prochain obstacle.
- Si une pièce du joueur peut prendre, le joueur doit effectuer une prise. Le TP limite chaque coup à une seule prise et laisse le choix entre les prises possibles.
- Un pion qui termine son coup sur sa dernière ligne devient une dame. Le joueur qui ne peut plus jouer perd la partie.

Sur le plateau, `P` et `D` représentent les pièces blanches, `p` et `d` les pièces noires. Un point indique une case noire libre.

## Sauvegarder et reprendre une partie

Depuis le dossier du projet, ouvre Python avec `.\.venv\Scripts\python.exe`, puis saisis :

~~~python
from dames import Partie

partie = Partie()
partie.jouer("d4", "e5")
partie.sauvegarder("partie.json")

reprise = Partie.charger("partie.json")
print(reprise.trait)         # noir
print(reprise.plateau["e5"])  # pion blanc
reprise.jouer("e7", "d6")
~~~

Le fichier JSON contient le joueur qui a le trait et les pièces du plateau. L’historique des coups repart vide après le chargement.

## Organisation du code

| Fichier ou classe | Rôle |
| --- | --- |
| `dames.py` · `Case` | Coordonnée immuable, utilisable comme clé de dictionnaire. |
| `dames.py` · `Piece`, `Pion`, `Dame` | Classe abstraite et règles de déplacement et de prise propres à chaque pièce. |
| `dames.py` · `Plateau` | Positions des pièces, coups autorisés, prises et promotions. |
| `dames.py` · `Coup`, `Partie` | Notation, historique, alternance des tours, victoire et sauvegarde. |
| `exceptions.py` | Erreurs métier, dont `CoupInvalideError` qui conserve le départ, l’arrivée et la raison du refus. |
| `main.py` | Lecture des coups et interface de jeu dans le terminal. |
| `tests/` | Tests fournis pour les huit étapes du TP. |

Le plateau connaît la position des pièces. Lorsqu’il demande les déplacements ou les prises d’une pièce, il lui fournit sa case et le plateau. Python choisit la méthode appropriée selon que l’objet est un pion ou une dame.

## Tests

Pour lancer les 99 tests du TP :

~~~powershell
.\.venv\Scripts\python.exe -m pytest -q
~~~

Pour vérifier uniquement la sauvegarde et le chargement :

~~~powershell
.\.venv\Scripts\python.exe -m pytest tests/test_etape8.py -q
~~~

