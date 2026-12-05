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

def mult8(x:int):
    return x*8

numbers = set()

for i in range(1,1000):
    nb = 0
    j = list(str(i))

    for c in j :
        if c == '1':
            nb2 = transfrom_y_to_z(nb, 1, 9)
        elif c == '2':
            nb2 = int_oct(nb)
        elif c == '3':
            nb2 =9*nb
        elif c == '4':
            nb2 = concY(nb, 3)
        elif c == '5':
            nb2 = transfrom_y_to_z(nb, 0, 9)
        elif c == '6':
            nb2 = remove_last_digit(nb)
        elif c == '7':
            nb2 = nb//2
        elif c == '8':
            nb2 = 8*nb
        elif c == '9':
            nb2 = concY(nb, 7)

        if nb2==nb:
            break
        print(nb2)
        nb = nb2
    numbers.add(nb)

print(numbers)
print(sum(numbers))