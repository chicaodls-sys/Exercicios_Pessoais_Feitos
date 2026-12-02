def Contabilizar_Pokedex():
    while True:
        KJH = list(map(float, input().split()))

        for i in range(len(KJH)):
            KJH[i] = int(round(KJH[i]))

        if len(KJH) == 3:
            verifysize = 0

            for i in range(len(KJH)):
                if 0 <= KJH[i] <= 100:
                    verifysize += 1

            if verifysize == len(KJH):
                break

        print("Valores invalidos")

    return KJH

Pokedex1 = Contabilizar_Pokedex()
Pokedex2 = Contabilizar_Pokedex()

Kanto = Pokedex1[0] + Pokedex2[0]

Johto = Pokedex1[1] + Pokedex2[1]

Hoenn = Pokedex1[2] + Pokedex2[2]

print()
print(str(Kanto) + " " + str(Johto) + " " + str(Hoenn))