def powerset(items):
    n=len(items)
    output=[]
    for mask in range(1<<n):
        subset=[]
        for i in range(n):
            if mask&(1<<i):
                subset.append(items[i])
        output.append(subset)
    return  output

data=[1,2,3,4,5]
print(len(powerset(data)))
print("bitwise powerset(data)")  
for i in powerset(data):
    print(i)
    