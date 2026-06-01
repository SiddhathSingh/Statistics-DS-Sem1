x=input("Enter a set")
set1=x.split()
print(set1)
set1.sort()
n=len(set1)
if n%2==0:
    mid1=set1[n//2]
    mid2=set1[n//2-1]
    median=(mid1+mid2)/2
else:
    median=set1[n//2]
print(median)

