with open("day2/data.txt",'r') as f:
    data = f.read()

s = dict()

for i in data:
    if i not in s :
        s[i]=1
    else:
        s[i]+=1

print(s)

m = s['r']*6+5+(s['v']-1)*6+4+(s['g']-1)*6+5+(s['y']-1)*6+5+(s['o']-1)*6

print(m)