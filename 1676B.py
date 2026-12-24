t = int(input())

for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    minimum = min(a)
    total = 0

    for i in range(n):
        total += a[i] - minimum

    print(total)