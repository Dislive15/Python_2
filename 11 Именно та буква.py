Text = input()

N = int(input())

Text1 = input()

if N < 0 or N > len(Text) or len(Text1) != 1:
    print("ОШИБКА")
else:
    if Text[N-1] == Text1:
        print("ДА")
    else:
        print("НЕТ")