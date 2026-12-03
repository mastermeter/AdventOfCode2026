data = []

with open("day3/data.txt") as f:
    for line in f.readlines():
        data.append(line.strip())

print(data)

s = 0

for x in range(len(data)):
    for y in range(len(data)):
        if data[x][y]=='#':
            if x == len(data)-1 or y == len(data)-1 :
                pass
            else :
                print(x,y)
                d = 1
                while d+x<len(data) and d+y<len(data):
                    print(data[x+d][y] == '#' and data[x][y+d] == '#' and data[x+d][y+d] == '#')
                    if data[x+d][y] == '#' and data[x][y+d] == '#' and data[x+d][y+d] == '#':
                        s+=1
                    d+=1

print(s)