from functools import cache
from math import comb, factorial

def split(n):
    h = n - (1 << (n.bit_length() - 1))
    g = n.bit_length() - 1 - h.bit_length()
    return g, h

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
def f(n, k):
    if n == 0:
        return 1
    g, h = split(n)
    return (k+1)**(g+1)*f(h,k+1) - k**(g+1)*f(h,k)

@cache
def s(n,j):
    if n == 0:
        return int(j==0)
    if not 1<=j<=n:
        return 0
    return s(n-1,j-1)+(n-1)*s(n-1,j)

@cache
def d(n,k,j):
    if j<=0:
        return 0
    if n==0:
        return s(k,k-j+1)
    g,h = split(n)
    return (k+1)**g*d(h,k+1,j) - k**(g+1)*d(h,k,j-1)

@cache
def u(n,k):
    if n==0:
        p=[1]
        for j in range(k):
            p=[(p[i-1] if i else 0)+(p[i]*j if i<len(p) else 0)
               for i in range(len(p)+1)]
        return tuple(p)
    p=u(n//2,k)
    if n%2:
        return (0,)+p
    return (0,)+tuple(sum(p[j]*comb(j,i) for j in range(i+1,len(p)))
                       for i in range(len(p)-1))

def sides(n,k,m,q):
    start=((n+1)&-(n+1)).bit_length()
    top=n.bit_count()+k
    return (sum(d(n,k,top-i+1)*a((1<<m)*((1<<(i-1))-1)+q)
                for i in range(start,top+1)),
            factorial(k)*f((n<<m)+q,k))

if __name__=='__main__':
    assert sides(0,2,1,0)==(4,2)
    assert sides(2,2,0,1)==(38,2)
    c5,c6=0,0
    for n in range(64):
        for k in range(1,7):
            p=u(n,k)
            top=n.bit_count()+k
            assert len(p)==top+1
            assert sum(p)==factorial(k)*f(n,k)
            assert all(p[i]==d(n,k,top-i+1) for i in range(1,top+1))
            c6+=1
            for m in range(6):
                for q in range(1<<m):
                    l,r=sides(n,k,m,q)
                    assert l==r*(k**(m-q.bit_length()) if n==0 else 1)
                    c5+=1
    print('Published #5 counterexamples: (4,2), (38,2).')
    print(f'Corrected #5: {c5} tuples; #6: {c6} full polynomial rows.')
