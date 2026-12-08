Text = input()

Min = Text

Max = Text

while 1:
    Text = input()

    if Text == "стоп":
        break

    if len(Text) < len(Min):
        Min = Text
    if len(Text) > len(Max):
        Max = Text

C_Min = len(Min)

for i in Min:
    if i in Max:
        C_Min -= 1

print("ДА" if C_Min == 0 else "НЕТ")