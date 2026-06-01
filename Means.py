x=[2,4,6,7]
f=[5,3,5,2]
fx=0
for i in range(len(x)):
    fx=fx+x[i]*f[i]
mean=fx/sum(f)
ex=0
for i in range(len(x)):
    ex = ex+x[i]*x[i] *f[i]
ef=0
for i in range(len(x)):
    ef = ef+x[i] *(f[i]*f[i])
exx=0
for i in range(len(x)):
    exx = exx+x[i]
eff=0
for i in range(len(f)):
    eff = eff+f[i]
print(mean)
print(sum(x))
print(sum(f))
print(fx)
print(ex)
print(ef)
print(exx*exx)
print(eff*eff)
