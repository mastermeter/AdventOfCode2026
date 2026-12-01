l=[]

with open('day1/data.txt','r') as f :
    for line in f.readlines():
        l.append(int(line))

a = dict()

for i in l :
    if i not in a:
        a[i]=1
    else : 
        a[i]+=1

sorted_dict = {key: value for key, 
               value in sorted(a.items(), 
                               key=lambda item: item[1])}
print(sorted_dict)

value_at_index = list(a.values())[-2]
print(value_at_index)