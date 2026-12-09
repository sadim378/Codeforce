t = int(input())

for i in range(t):
    s = input()
    n = len(s)

    mid = n // 2

    if n % 2 == 0 and s[:mid] == s[mid:]:
        print("YES")
    else:
        print("NO")