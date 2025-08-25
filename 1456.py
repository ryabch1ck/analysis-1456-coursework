import math

def function_eilera(n):
    i = 2
    fi = n
    while i * i <= n:  
        if n % i == 0:
            fi *= (1 - 1 / i)  
            while n % i == 0:  
                n = n // i
        i += 1
    if n > 1:
        fi *= (1 - 1 / n) 
    return int(fi)
        
def vse_deliteli(n):
    delit = set()
    i = 1
    while i*i <= n:
        if n % i == 0:
            delit.add(i)
            delit.add(n//i)
        i+=1
    return sorted(delit)

def pow_mod(A,x,N):
    result = 1
    A = A % N  
    while x > 0:
        if x % 2 == 1:  
            result = (result * A) % N
        A = (A * A) % N  
        x = x // 2  
    return result
    

def general(A,N):
    delit = vse_deliteli(function_eilera(N))
    for x in delit:
        if pow_mod(A,x,N) == 1:
            return x
        
A,N = map(int, input().split())
if math.gcd(A,N) == 1:
    result = general(A,N)
    print(result)
else:
    print(0)