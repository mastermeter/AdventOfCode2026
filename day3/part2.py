data = []


def in_boundaries(c, size):
    if 0 <= c < size:
        return True
    return False

with open("day3/data.txt") as f:
    for line in f.readlines():
        data.append(line.strip())


c = 0
#print(data)

L = len(data)

#print(L)

for x1 in range(L-1):
    for y1 in range(L-1):
        if data[x1][y1] == '#':
            #print((x1,y1))
            for x2 in range(x1, L):
                for y2 in range(y1+1, L):
                    if data[x2][y2]=='#':

                        #print((x1,y1),(x2,y2))

                        dx = x2-x1
                        dy = y2-y1

                        x3 = x1+dy
                        y3 = y1-dx

                        x4 = x2+dy
                        y4 = y2-dx

                        #print((x1,y1),(x2,y2),(x3,y3),(x4,y4))

                        if (in_boundaries(x3,L) and in_boundaries(y3, L) and in_boundaries(x4, L) and in_boundaries(y4, L)):
                            #print(data[x1][y1], data[x2][y2], data[x3][y3], data[x4][y4])
                            if data[x3][y3] == '#' and data[x4][y4] == '#':
                                c+=1

print(c)