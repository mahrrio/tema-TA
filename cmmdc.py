def cmmdc_recursiv(a, b):
    if b == 0:
        return a
    else:
        return cmmdc_recursiv(b, a % b)

numar1 = 48
numar2 = 18

rezultat = cmmdc_recursiv(numar1, numar2)
print(f"CMMDC({numar1}, {numar2}) este: {rezultat}")