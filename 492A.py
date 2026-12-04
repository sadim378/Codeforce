n = int(input())

height = 0
cubes = 0
level = 1

while True:
    cubes += level

    if n >= cubes:
        n -= cubes
        height += 1
        level += 1
    else:
        break
print(height)