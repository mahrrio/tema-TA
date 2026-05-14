def rezolva_labirint(labirint, x, y, solutie):
    Randuri = len(labirint)
    Coloane = len(labirint[0])

    if x == Randuri - 1 and y == Coloane - 1:
        solutie[x][y] = 1
        return True

    if 0 <= x < Randuri and 0 <= y < Coloane and labirint[x][y] == 1 and solutie[x][y] == 0:

        solutie[x][y] = 1

        if rezolva_labirint(labirint, x, y + 1, solutie):
            return True

        if rezolva_labirint(labirint, x + 1, y, solutie):
            return True

        if rezolva_labirint(labirint, x, y - 1, solutie):
            return True

        if rezolva_labirint(labirint, x - 1, y, solutie):
            return True

        solutie[x][y] = 0
        return False

    return False

labirint = [
    [1, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 1, 0, 0],
    [1, 1, 1, 1]
]

n, m = len(labirint), len(labirint[0])
solutie = [[0 for _ in range(m)] for _ in range(n)]

if rezolva_labirint(labirint, 0, 0, solutie):
    print("Drumul găsit este (marcat cu 1):")
    for rand in solutie:
        print(rand)
else:
    print("Nu există soluție pentru acest labirint.")