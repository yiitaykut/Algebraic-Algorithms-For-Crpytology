#Question 1-B

def add(a,b,n):
    return (a + b) % n
print(add(3,4,5))
def multi(a,b,n):
    return (a * b) % n
print(multi(3,6,5))
def neg(a,n):
    return (-a) % n
print(neg(11,7))

def extended_euclid(a,b):    #returns gcd(a,b) = e and x,y such that xa + yb = gcd(a,b)
    if a == 0:
        return b, 0, 1
    e, c, d = extended_euclid(b % a, a) # gcd(a,b) = xa+yb = gcd(b%a, a) = c(b%a) + d*a = c(b - (b//a)*a) + d*a = cb + (d - (b//a)*c)a then  y = c and x = d - (b//a)*c
    x = d - (b // a) * c 
    y = c
    return e, x, y

def is_inverse(a,n):
    e,c,d = extended_euclid(a, n)
    if e == 1:
        return True
    else:
        return False
print(is_inverse(3, 11))

def inverse(a,n):
    x,y,z = extended_euclid(a, n)
    if x != 1:
        raise ValueError(f"No inverse for {a} modulo {n} since gcd is {y}")
    return y % n

print(inverse(3, 11))

#Question 1-C
"""def modular_exp(a, b, c): 
    d = 1
    for i in range(b):
        d = (d * a) % c
    return d
print(modular_exp(3, 3, 5))""" #this took way too long for large b, so we need to do it more efficiently (because it is o(b))

def modular_exp(a, b, c): # we can do this because x*y mod c = (x mod c)*(y mod c) mod c
    d = 1
    a = a % c
    while b >=1:
        if (b % 2) == 1:
            d = (d * a) % c
            b = b - 1
        else:
            b = b // 2 
            a = (a * a) % c
    return d
print(modular_exp(3, 3, 5))

#Question 1-E

def rse_keygen(p,q):
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    d = inverse(e, phi)
    return e, d, n
print(rse_keygen(67, 58))

def rse_enc(m, e, n):
    return modular_exp(m, e, n)
print(rse_enc(65, 21, 310))

def rse_dec(c, d, n):
    return modular_exp(c, d, n)
print(rse_dec(2790, 2753, 310))
