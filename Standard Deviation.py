x = [1,2,3,4,5]
sm = 0
mean = sum(x)/len(x)
for i in range(len(x)):
    sm=sm+(x[i]-mean)**2
rmse=(sm/len(x))**0.5
print(mean)
print(rmse)
