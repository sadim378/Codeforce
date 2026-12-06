t = int(input())

for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    smallest = min(a)
    position = a.index(smallest)

    a[position] += 1

    product = 1

    for num in a:
        product *= num

    print(product)