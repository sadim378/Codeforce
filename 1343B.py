t = int(input())

for i in range(t):
    n = int(input())

    if n % 4 != 0:
        print("NO")

    else:
        half = n //2

        even = []
        odd = []

        for j in range(1, half + 1):
            even.append(j * 2)

        for j in range(1, half):
            odd.append(j * 2 - 1)

        last = sum(even) - sum(odd)

        odd.append(last)

        print("YES")
        print(*(even + odd))