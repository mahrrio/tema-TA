def ackermann(m, n):
    if m == 0:
        return n + 1

    elif n == 0:
        return ackermann(m - 1, 1)

    else:
        return ackermann(m - 1, ackermann(m, n - 1))


m = 3
n = 2
print(f"Rezultatul Ackermann({m}, {n}) recursiv este: {ackermann(m, n)}")