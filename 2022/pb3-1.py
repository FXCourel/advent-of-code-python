import Inputs.input as getInput

data = getInput.colonne_basique()

sum = 0
for string in data:
    mg = string[0:int(len(string)/2)]
    md = string[int(len(string)/2):len(string)]
    print(mg, md)
    for e in mg:
        if e in md:
            if e in "AZERTYUIOPQSDFGHJKLMWXCVBN":
                sum+=ord(e)-38

            elif e in "azertyuiopqsdfghjklmwxcvbns":

                sum+=ord(e)-96
            break
print(sum)