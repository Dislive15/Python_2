N = int(input())

for i in range(N):
    for i1 in range(N):
        print(chr(ord("A")+i)+str(i1+1),end=' ')
    print()