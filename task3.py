n = 4

a = [i for i in reversed(range(1, n+1))]
b = []
c = []

print(f"A: {a}, B: {b}, C: {c}")


def hanoi_tower(n, a, c, b):
    if n == 0:
        return
    hanoi_tower(n-1, a, b, c)
    c.append(a.pop(-1))
    hanoi_tower(n-1, b, c, a)
    

hanoi_tower(n, a, c, b)

print(f"A: {a}, B: {b}, C: {c}")