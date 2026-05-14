def combinari(n, k):
    if k == 0 or k == n:
        return 1
    return combinari(n - 1, k - 1) + combinari(n - 1, k)


def bell(n):
    if n == 0:
        return 1

    suma = 0
    for k in range(n):
        suma += combinari(n - 1, k) * bell(k)

    return suma

n_elemente = 9
print(f"Numărul de partiții (Numărul lui Bell) pentru o mulțime cu {n_elemente} elemente este:")
print(bell(n_elemente))