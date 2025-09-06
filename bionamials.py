from sympy import randprime
import random

# Step 1: Generate primes p and q
p = randprime(100, 1000)  # Random prime between 100 and 1000
q = randprime(100, 1000)  # Random prime between 100 and 1000

# Ensure p and q are distinct
while p == q:
    q = randprime(100, 1000)

# Step 2: Compute N = p * q
N = p * q

# Step 3: Choose random exponents i and j
i = random.randint(0, 10)  # Random exponent for p
j = random.randint(0, 10)  # Random exponent for q

# Step 4: Compute p^i * q^j mod N
result = (pow(p, i, N) * pow(q, j, N)) % N

# Output results
print(f"Generated primes: p = {p}, q = {q}")
print(f"N = p * q = {N}")
print(f"Exponents: i = {i}, j = {j}")
print(f"p^i * q^j mod N = {result}")
