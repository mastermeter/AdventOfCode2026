def transfrom_y_to_z(x : int, y: int, z: int):
    a = list(str(x))
    for i in range(len(a)):
        if a[i]==str(y):
            a[i]=str(z)
    b = "".join(a)
    return int(b)
    
def int_oct(x : int):
    x_oct = oct(x)
    x_convert = x_oct[2:]
    return int(x_convert)

def concY(x: int, y:int):
    if x==0:
        return y
    else :
        x=list(str(x))
        x.append(str(y))
        x = "".join(x)
        return int(x)

def remove_last_digit(x:int):
    if x < 10 :
        return 0
    else:
        x1 = list(str(x))
        x1.pop(-1)
        x2 = "".join(x1)
        return int(x2)

nb = 0

numbers = set()

from collections import deque

def explore_under_10000(start=0):
    visited = set()
    queue = deque([start])

    while queue:
        nb = queue.popleft()

        if nb > 10000 or nb in visited:
            continue

        visited.add(nb)
        print(nb)

        candidates = [
            transfrom_y_to_z(nb, 1, 9),
            int_oct(nb),
            9 * nb,
            concY(nb, 3),
            transfrom_y_to_z(nb, 0, 9),
            remove_last_digit(nb),
            nb // 2,
            nb * 8,
            concY(nb, 7),
        ]

        for nb2 in candidates:
            if nb2 != nb and nb2 < 10000 and nb2 not in visited:
                queue.append(nb2)
            elif nb2!=nb and nb2>= 10000 and nb2 not in visited:
                queue.append(nb)

    return sum(visited)


print(explore_under_10000())