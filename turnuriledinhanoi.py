def hanoi(n, sursa, destinatie, auxiliar):
    if n == 1:
        print(f"Mută discul 1 de pe tija {sursa} pe tija {destinatie}")
        return

    hanoi(n - 1, sursa, auxiliar, destinatie)

    print(f"Mută discul {n} de pe tija {sursa} pe tija {destinatie}")

    hanoi(n - 1, auxiliar, destinatie, sursa)

n_discuri = 3
print(f"Pașii pentru {n_discuri} discuri:")
hanoi(n_discuri, 'A', 'C', 'B')