t = int(input())

for i in range(t):
    x = input()

    digit = int(x[0])
    length = len(x)

    previous = (digit - 1) * 10
    current = length * (length + 1) // 2

    answer = previous + current

    print(answer)