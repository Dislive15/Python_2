Max_N = int(input())

N = int(input())

Text1 = ""

for i in range(N):
    Text = input()

    if len(Text) <= Max_N:
        Text1 += Text+"\n"
    else:
        Text1 += Text[:Max_N-3]+"...\n"

print(Text1)