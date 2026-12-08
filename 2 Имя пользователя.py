Text = input()

for i in Text:
    if not (97 <= ord(i) <= 122 or 48 <= ord(i) <= 57 or ord(i) == 95):
        print(f"Неверный символ: {i}")
        break
else:
    print("OK")
