sm = {}

for i in range(3):
    opsub = input("please enter one of your subjects ")
    opmark = int(input("please enter the mark of your selected subject "))
    sm[opsub] = opmark

total = sum(sm.values())
average=total/len(sm)
highest = max(sm.values())

print(average)
print(highest)