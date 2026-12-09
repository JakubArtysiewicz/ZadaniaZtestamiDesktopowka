def czyPeselPoprawny(pesel):
    pesel = str(pesel)
    wagi = [1,3,7,9,1,3,7,9,1,3]
    s = 0
    for i in range(len(wagi)):
        s += (int(pesel[i]) * wagi[i])
    m = s % 10
    if m == 0:
        r = 0
    else:
        r = 10-m
    return str(r) == pesel[-1]

def peselPlec(pesel):
    pesel = str(pesel)
    if int(pesel[-2]) % 2 == 0:
        return "K"
    return "M"
