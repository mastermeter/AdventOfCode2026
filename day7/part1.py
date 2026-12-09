import re

data = dict()

with open("day7/data.txt") as f:
    for line in f.readlines():
        id = re.search("[A-Z]+", line).group()
        if "at" in line:
            data[id]=[int(x) for x in re.findall(r"\d+", line)]
                
        elif "between" in line:
            match = re.search(r"between ([A-Z]+) and ([A-Z]+)", line)
            data[id] = [match.group(1), match.group(2)]
        else :
            match = re.search(r"((?:\+|\-)?\d+),((?:\+|\-)?\d+) from ([A-Z]+)", line)
            data[id] = [(match.group(1), match.group(2)), match.group(3)]

def shovel(id : str) -> tuple[int]:
    print(data[id])
    if all(isinstance(x, int) and not isinstance(x, bool) for x in data[id]):
        print("Fixé")
        print(id, ":", data[id])
        return data[id]
    elif any(isinstance(x, tuple) for x in data[id]) :
        print("Décalage")
        delta = shovel(data[id][1])
        return (delta[0]+int(data[id][0][0]), delta[1]+int(data[id][0][1]))
    else :
        print("Milieu")
        print(id, data[id][0])
        print(id, data[id][1])

        x = shovel(data[id][0])
        y = shovel(data[id][1])
        print(x)
        print(y)
        return ((x[0]+y[0])//2,(x[1]+y[1])//2)
    
print(shovel("X"))