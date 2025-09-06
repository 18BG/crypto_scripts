import requests
from Crypto.Util.Padding import pad


def cryptBlock(plain):
	response = requests.get(f"http://aes.cryptohack.org/ecb_oracle/encrypt/{plain}/")
	response = response.json()['ciphertext']
	byte = bytes.fromhex(response)
	liste = [list(byte[i:i+16]) for i in range(0, len(byte), 16)]
	return liste

knownflag = ""
index = 8

plaintext = "61"

found = False

print("*"*80)

for i in range(0, 32):
	found = False
	paded = plaintext * (index + i)

	listeC = cryptBlock(paded)
	for j in range(32, 127):
		curr = chr(j) + knownflag
		toSent = pad(curr.encode(), 16)
		print(f"Block {i} - element {j} -- {toSent}")
		toSent = toSent.hex()
	
		listeD = cryptBlock(toSent)
		
		if listeD[0] == listeC[-1] or listeD[0] == listeC[-2] or listeD[0] == listeC[-3]:
			found = True
			print(curr)
			print(chr(j))
			knownflag = curr
			break		
	if found:
		print(f"Un caractere de plus: {len(knownflag)}")
	else:
		print("weird")
print(f"Fini , flag = : {knownflag}")
print("*"*80)		




#print("*"*80)
#print()

#multi = int(input("give a give multi : "))

#choice = int(input("choice : "))

#if choice == 2:
#	plaintext = "}"
#	
#	plaintext = pad(plaintext.encode(), 16) 
#	plaintext = plaintext.hex()
#
#print(plaintext)

#print()

#response = requests.get(f"http://aes.cryptohack.org/ecb_oracle/encrypt/{plaintext}/")

#response = response.json()['ciphertext']

#print(response)

#byte = bytes.fromhex(response)
#liste = [list(byte[i:i+16]) for i in range(0, len(byte), 16)]

#print(liste)
#if choice == 1:
#	print(liste[-1])
#else:
#	print(liste[0])
#print(len(byte))

#print("*"*80)
