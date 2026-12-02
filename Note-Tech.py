def Contabilizar_Cadernos():
    while True:
        ABCD = list(map(float, input().split()))

        for i in range(len(ABCD)):
            ABCD[i] = int(round(ABCD[i]))

        if len(ABCD) == 4:
            verifysize = 0

            for i in range(len(ABCD)):
                if 0 <= ABCD[i] <= 100:
                    verifysize += 1

            if verifysize == len(ABCD):
                break

        print("Valores invalidos")

    return ABCD

Entry = Contabilizar_Cadernos()

A = Entry[0]
B = Entry[1]
C = Entry[2]
D = Entry[3]

Exit1 = A*B
Exit2 = Exit1 - C
Exit3 = Exit2/D

print()
print(str(Exit1) + " " + str(Exit2) + " " + str(Exit3))