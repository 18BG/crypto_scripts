
def gcd(a,b):
    while b!= 0:
        # remainder = a % b
        # print(f"{a} = {a//b} * {b} + {remainder}")
        # a = b
        # b = remainder
        a, b = b , a%b
    return a


def extended_gcd(a, b):
    # Initialisation des variables
    u, v = 1, 0
    u1, v1 = 0, 1

    while b != 0:
        # Effectuer la division euclidienne
        q = a // b  # Quotient
        r = a % b   # Reste

        # Mettre à jour a et b
        a, b = b, r

        # Mettre à jour u et v
        u, u1 = u1, u - q * u1
        v, v1 = v1, v - q * v1

    return a, u, v

# Définir p et q
p = 26513
q = 32321

n1 = 311
n2 = 17

# gcd, u, v = extended_gcd(p, q)

# print(f"gcd({p}, {q}) = {gcd}")
# print(f"Les entiers u et v sont : u = {u}, v = {v}")
# print(f"Vérification : {p} * {u} + {q} * {v} = {p*u + q*v}")


#My funct#
def exetendedGcd(a,b):
    u1, v1 = 1 ,0
    u2 , v2 = 0,1
    while b != 0:
        q = a // b
        r =  a % b
        a, b = b , r
        u1 , u2 = u2 , u1 - q * u2 
        v1 , v2 = v2, v1 - q * v2
    return a, u1 , v1
#print(exetendedGcd(n1,n2))
################
##congruence
#11 ≡ x mod6
#8146798528947 ≡ y mod17
x = 11%6
y = 8146798528947%17
print(f"{x} === {y}")