def printMatrice(matrice):
    print()
    for a in matrice:
        for b in a:
            print(b, end="")
        print()
    print()

def printMapFromCoords(CoordsTab: list, charPrint="#", charMode="Modulo", reverse=False):
    if reverse:
        CoordsTab.reverse()
    # print(CoordsTab)
    lx = [e[0] for e in CoordsTab]
    ly = [e[1] for e in CoordsTab]
    xmin = min(lx)
    xmax = max(lx)
    ymin = min(ly)
    ymax = max(ly)
    matrice = [["." for _ in range(xmax-xmin+1)] for _ in range(ymax-ymin+1)]
    cx = -xmin
    cy = ymax
    if xmin <= 0 <= xmax and ymin <= 0 <= ymax:
        matrice[cy][cx] = "▣"
    n = 0 if not reverse else len(CoordsTab)-1
    for coord in CoordsTab:
        matrice[cy-coord[1]][cx+coord[0]] = charPrint[n%len(charPrint)] if charMode == "Modulo" else charPrint[min(n, len(charPrint)-1)] if charMode == "Last" else "WRONG CHARMODE"
        n = (n+1) if not reverse else (n-1)
    for i in range(len(matrice)):
        matrice[i].insert(0, "= " if (ymax-i) % 10 == 0 else "  ")
    # matrice.insert(0, [" " for i in range(0, len(matrice[0]))])
    matrice.insert(0, [" " if i < 2 else "=" if ((xmin+i-2)% 10) == 0 else " " for i in range(0, len(matrice[0]))])
    printMatrice(matrice)