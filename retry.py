#a = b*q + r

def extendedGdc(a,b):
	u, v = 1, 0
	u1, v1 = 0, 1
	while b!= 0:
		q = a // b
		temp = b
		b = a - q * b
		a = temp
		u, u1 = u1, u - q * u1
		v, v1 = v1, v - q * v1

	return a, u, v


print(extendedGdc(26513,32321))

