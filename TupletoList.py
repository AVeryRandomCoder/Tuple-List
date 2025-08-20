Tuple = (1,2,3,4)
print(Tuple)

List1 = list(Tuple)
print(List1)

# EZ NO SKILL, HAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAHAHAHAHAHAHHAHAHAAHAAHAHHAAHAHAHAHAHA

List2 = []

for item in Tuple:
    List2.append(item)
print(List2)

List3 = [*Tuple]
print(List3)

List4 = [item for item in Tuple]
print(List4)