t = int(input())

for i in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    unique = list(set(a))

    if len(unique) == 1:
        print("Yes")

    elif len(unique) == 2:
        count1 = a.count(unique[0])
        count2 = a.count(unique[1])

        if abs(count1 - count2) <= 1:
            print("Yes")
        else:
            print("No")

    else:
        print("No")