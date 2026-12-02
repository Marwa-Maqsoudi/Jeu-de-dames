from dames import Partie
from exceptions import ErreurDames


def lire_coup(texte: str) -> tuple[str, str]:
    morceaux = texte.replace("-", " ").replace("x", " ").split()
    if len(morceaux) != 2:
        raise ValueError("tapez deux cases, par exemple c3 d4")
    return morceaux[0], morceaux[1]


def main() -> int:
    partie = Partie()
    print(partie.plateau)

    gagnant = partie.gagnant
    while gagnant is None:
        texte = input(f"{partie.trait} > ").strip()

        if texte == "quitter":
            print("Partie abandonnée.")
            return 0

        try:
            depart, arrivee = lire_coup(texte)
            coup = partie.jouer(depart, arrivee)
        except (ErreurDames, ValueError) as erreur:
            print(f"Refusé : {erreur}")
            continue

        print(coup)
        print(partie.plateau)
        gagnant = partie.gagnant

    print(f"Les {gagnant}s gagnent !")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())