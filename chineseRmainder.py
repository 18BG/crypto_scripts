from Crypto.Util.number import *
"""
x ≡ 2 mod 5
x ≡ 3 mod 11
x ≡ 5 mod 17
"""
priint((2*11*17*inverse(11*17,5) + 3*5*17*inverse(5*17,11) + 5*5*11*inverse(5*11,17)) % 935)



#with sympy library

from sympy.ntheory.modular import crt

moduli = [5, 11, 17]
remainders = [2, 3, 5]

a, N = crt(moduli, remainders)
print(a)  # Output: 872


#By hand 
def crt(remainders, moduli):
    # Compute product of all moduli
    N = 1
    for m in moduli:
        N *= m
    
    # Calculate the solution using CRT formula
    result = 0
    for a_i, n_i in zip(remainders, moduli):
        N_i = N // n_i
        inv = pow(N_i, -1, n_i)  # Modular inverse
        result += a_i * N_i * inv
    
    return result % N

# Given congruences: x ≡ 2 mod 5, x ≡ 3 mod 11, x ≡ 5 mod 17
remainders = [2, 3, 5]
moduli = [5, 11, 17]

a = crt(remainders, moduli)
print(a)  # Output: 872
