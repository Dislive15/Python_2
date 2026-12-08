N = int(input())

Text1 = ""

for i in range(N):
    Text = input()

    if "кот" in Text or "Кот" in Text:
        for i1 in range(len(Text)):
            if Text[i1:i1+2] == "кот" or  Text[i1:i1+2] == "Кот":
                Text1 += f"{i} {i1}\n"

print(Text1)