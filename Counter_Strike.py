def Contabilizar_abates():
    while True:
        lp = list(map(float, input().split()))

        for i in range(len(lp)):
            lp[i] = int(round(lp[i]))

        if len(lp) == 2:
            verifysize = 0

            for i in range(len(lp)):
                if 0 <= lp[i] <= 100:
                    verifysize += 1

            if verifysize == len(lp):
                break

        print("Valores invalidos")

    return lp


Rodada1 = Contabilizar_abates()
Rodada2 = Contabilizar_abates()
Rodada3 = Contabilizar_abates()

L = Rodada1[0] + Rodada2[0] + Rodada3[0]

P = Rodada1[1] + Rodada2[1] + Rodada3[1]

if L > P:
    print("Lucas")

if L < P:
    print("Pedro")

if L == P:
    print("Empate")