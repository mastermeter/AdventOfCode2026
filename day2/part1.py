a = ['r','o','y','g','b','v']

with open("day2/data.txt",'r') as f:
    data = f.read()

m = 0
s = 'r'

for i in data:
    if i == s :
        m+=6
    elif a.index(i)>a.index(s):
        m+=a.index(i)-a.index(s)
    else :
        m+=6-a.index(s)+a.index(i)
    s=i

print(m)