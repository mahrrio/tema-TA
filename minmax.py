def gaseste_min_max(sir):
    if len(sir) == 1:
        return sir[0], sir[0]

    if len(sir) == 2:
        return (min(sir[0], sir[1]), max(sir[0], sir[1]))

    mijloc = len(sir) // 2

    min_stanga, max_stanga = gaseste_min_max(sir[:mijloc])

    min_dreapta, max_dreapta = gaseste_min_max(sir[mijloc:])

    min_final = min_stanga if min_stanga < min_dreapta else min_dreapta
    max_final = max_stanga if max_stanga > max_dreapta else max_dreapta

    return min_final, max_final


numere = [34, 12, 98, 5, 67, 1, 45, 88]
minim, maxim = gaseste_min_max(numere)

print(f"Șirul este: {numere}")
print(f"Minimul este: {minim}")
print(f"Maximul este: {maxim}")