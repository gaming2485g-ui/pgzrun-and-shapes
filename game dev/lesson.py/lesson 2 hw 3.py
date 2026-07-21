ff = {}
for i in range(5):
    opff = input("whats you favorite fruit ")
    if opff in ff:
        ff[opff] += 1
    else:
        ff[opff] = 1

print(ff)