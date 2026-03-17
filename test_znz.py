#Question 1-D and 1-E


def extended_euclid(a,b):    #returns gcd(a,b) = e and x,y such that xa + yb = gcd(a,b)
    if a == 0:
        return b, 0, 1
    e, c, d = extended_euclid(b % a, a) # gcd(a,b) = xa+yb = gcd(b%a, a) = c(b%a) + d*a = c(b - (b//a)*a) + d*a = cb + (d - (b//a)*c)a then  y = c and x = d - (b//a)*c
    x = d - (b // a) * c 
    y = c
    return e, x, y

def inverse(a,n):
    x,y,z = extended_euclid(a, n)
    if x != 1:
        raise ValueError(f"No inverse for {a} modulo {n} since gcd is {y}")
    return y % n

print(inverse(3, 11))

def modular_exp(a, b, c): # we can do this because x*y mod c = (x mod c)*(y mod c) mod c
    d = 1
    for i in range(b):
        d = (d * a) % c
    return d
print(modular_exp(3, 3, 5))


