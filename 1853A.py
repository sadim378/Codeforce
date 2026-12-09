t = int(input())

for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    minimum = float('inf')

    for i in range(n - 1):
        diff = a[i + 1] - a[i]
        minimum = min(minimum, diff)

    if minimum < 0:
        print(0)
    else:
        print(minimum // 2 + 1)