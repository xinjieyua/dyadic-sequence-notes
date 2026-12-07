from functools import cache
from math import comb, factorial

@cache
def a(n):
    if n == 0:
        return 1
    if n % 2:
        return a(n // 2)
    r = n // 2
    L = r & -r
    return a(r) + a(r-L) + a(n-L)

@cache
def S(n,k):
    if n==0:
        return int(k==0)
    if not 1<=k<=n:
        return 0
    return S(n-1,k-1)+k*S(n-1,k)

def B(i,j,p):
    num=sum((-1)**t*comb(j,t)*(i-t)**p for t in range(j+1))
    assert num%factorial(j)==0
    return num//factorial(j)

def original(n,p,m):
    r=n-p
    return sum((-1)**(n-i)*factorial(i)*i**m*(
        (i-p+1)*S(n,i)-S(r,i-p)+
        sum((p-j-1)*S(r,i-j)*B(i,j,p) for j in range(p-1)))
        for i in range(1,n+1))

def simplified(n,p,m):
    r=n-p
    return sum((-1)**(n-j)*j**(p+1)*(j**r-(j-1)**r)*
               sum(comb(i,j)*i**m for i in range(j,n+1))
               for j in range(1,n+1))

if __name__=='__main__':
    c=0
    for n in range(3,16):
        for p in range(1,n-1):
            K=2**n-2**p-1
            for m in range(9):
                assert a(K<<m)==original(n,p,m)==simplified(n,p,m)
                c+=1
    assert c==819
    print('819 tuples checked: original recurrence, proposed formula, simplified sum.')
    print([a(5<<m) for m in range(4)])
