N = int(input())

Text1 = ""

for i in range(N):
    Text = input()

    if Text[:4] == "не " or Text[:3] == "Не ":
        Text1 += Text[3:]
    else:
        Text1 += Text
    Text1 += "\n"

print(Text1)