N = int(input())

Text1 = ""

for i in range(N):
    Text = input()

    if Text[:2] == "%%":
        Text1 += Text[2:]+"\n"
    elif Text[:3] == "####":
        break
    else:
        Text1 += Text+"\n"

print(Text1)