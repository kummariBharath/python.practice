a=[1,2,2,3]
b=[2,2,3,4]
s=set()
for i in range(len(a)):
    for j in range(len(b)):
        if a[i] and b[j] not in s:
            s.add(a[i])
            s.add(b[j])
print(sorted(s))            
        