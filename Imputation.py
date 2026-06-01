data = [5,8,None,7,10]
s=0
count=0
for x in data:
    if x is not None:
        s+=x
        count+=1
mean = s/count;
imp_data=data[:]
for i in range (len(imp_data)):
    if imp_data[i] is None:
        imp_data[i]=mean
print(imp_data)
print(mean)