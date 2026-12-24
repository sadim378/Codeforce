t = int(input())

for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    total = sum(a)

    print(-total)