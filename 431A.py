a = list(map(int, input().split()))
s = input()

total = 0

for ch in s:
    total += a[int(ch) - 1]


print(total)