Text1, Text2 = input(), input()

C = 0
B = 0

for i in range(len(Text1)):
    for i1 in range(len(Text2)):
        if Text1[i] == Text2[i1] and i == i1:
            B += 1
        if Text1[i] == Text2[i1] and i != i1:
            C += 1

print(B,C)