# A.-Square
t = int(input())
for _ in range(t):
    lst1 = []
    lst2 = []
    for i in range(4):
        x, y = map(int, input().split())
        lst1.append(x)
        lst2.append(y)
    _max = max(lst1)
    _min = min(lst1)
    print((_max - _min) ** 2)
