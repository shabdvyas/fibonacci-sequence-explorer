"""Fibonacci sequence explorer."""
def fib_pair(n):
    if n==0: return (0,1)
    a,b=fib_pair(n//2); c=a*(2*b-a); d=a*a+b*b
    return (d,c+d) if n%2 else (c,d)
def fib(n): return fib_pair(n)[0]
def zeckendorf(n):
    fibs=[]; a,b=1,2
    while a<=n: fibs.append(a); a,b=b,a+b
    out=[]
    for f in reversed(fibs):
        if f<=n: out.append(f); n-=f
    return out
def pisano(m):
    a,b=0,1
    for i in range(1,m*m+1):
        a,b=b,(a+b)%m
        if a==0 and b==1: return i
    return None
def demo():
    print("First 15:",[fib(i) for i in range(15)])
    print("F(100) =",fib(100))
    for n in (10,20,30): print(f"F({n+1})/F({n}) = {fib(n+1)/fib(n):.10f}")
    print("Zeckendorf(100):",zeckendorf(100),"sum",sum(zeckendorf(100)))
    print("Pisano periods:",{m:pisano(m) for m in (2,3,5,10)})
if __name__=="__main__": demo()
