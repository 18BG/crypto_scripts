import requests
def encrypt():
	response = requests.get(f"http://aes.cryptohack.org/ecbcbcwtf/encrypt_flag/")
	response = response.json()['ciphertext']
	return response

def decrypt(payload):
	response = requests.get(f"http://aes.cryptohack.org/ecbcbcwtf/decrypt/{payload}/")
	print(response.json())
	response = response.json()['plaintext']
	return response

cipheriv = encrypt()#"85fd9d11257a88a906c58fe521e96ee2277cf294ab6450b3d28e6d86140dfdbc70c7a50829d4ddf5e70f6bdb24c4edab"

cipheriv = bytes.fromhex(cipheriv)

#print(cipheriv)

iv, ciphertext = cipheriv[:16], cipheriv[16:]

#liste = [list(ciphertext[i:i+16]) for i in range(0, len(ciphertext), 16)]

#print(f"La liste {liste}")
#print(len(liste))

iv2 = ciphertext[:16]
cit = ciphertext
ciphertext = ciphertext.hex()

# print(f"IV = {iv}")

# print(ciphertext[:16])

dec1 = decrypt(ciphertext)

dec1 = bytes.fromhex(dec1)
print(f"len de dec1 = {len(dec1)}")
print(f"len de iv = {len(iv)}")
liste = [list(dec1[i:i+16]) for i in range(0, len(dec1), 16)]
#print(liste)
print(f"Xor de {dec1[:16]} et {iv}")

xoring1 = bytes([b1 ^ b2 for b1, b2 in zip(dec1[:16], iv)])

print(f"Xor : {xoring1}")

print("*"*20)
xoring2 = bytes([b1 ^ b2 for b1, b2 in zip(dec1[16:], cit[:16])])
print(f"Xor : {xoring2}")
plain = xoring1 + xoring2
print(f"Plain : {plain}")
# print(f"IV2 = {iv2}")

#dec2 = decrypt(ciphertext[16:])

#dec2 = bytes.fromhex(dec2)


#print(f"Xor de {dec2} et {iv2}")

#xoring = bytes([b1 ^ b2 for b1, b2 in zip(dec2, iv2)])

#print(f"Xor : {xoring.decode()}")


Xor : b'\xcd\xad\xc1lC\x1a\xe9\xf9]Z\x10\x14\xd5b\x81\xda'



#  Attack Steps
# Call encrypt_flag() to get the ciphertext (IV + encrypted flag).
# Split the ciphertext into the IV and the encrypted flag., if the encrypted flag is more than 16 bytes, the first block 16 part will
# the iv for the second block
# Decrypt the encrypted flag using ECB mode.
# XOR the decrypted output with the IV to recover the flag.
