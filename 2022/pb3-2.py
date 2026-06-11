import Inputs.input as getInput

data = getInput.colonne_basique()

sum = 0
for i in range(100):
    mg = data[3*i]
    m = data[3*i+1]
    md = data[3*i+2]
    print(mg, m, md)
    for e in mg:
        print(e)
        if e in md and e in m:
            if e in "AZERTYUIOPQSDFGHJKLMWXCVBN":
                sum+=ord(e)-38
                print(e, ord(e)-38)

            elif e in "azertyuiopqsdfghjklmwxcvbn":
                print(e, ord(e)-96)

                sum+=ord(e)-96
            break
print(sum)