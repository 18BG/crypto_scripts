import requests
from Crypto.Cipher import AES

def getEncrypted():
    result = requests.get(f'https://aes.cryptohack.org/symmetry/encrypt_flag/')
    result = result.json()
    return result['ciphertext']

def encrypt(plaintext: str, ivHex: str):
    
    result = requests.get(f'https://aes.cryptohack.org/symmetry/encrypt/{plaintext}/{ivHex}/')
    return result.json()
    
def checkAndAddToBook(plaintext: str, ivHex: str,index:int=0,cypherBytes:bytes=b"",palintexIndex:int=0):
    encrypted = encrypt(plaintext, ivHex)
    ciphert = encrypted['ciphertext']
    encryptedBytes = bytes.fromhex(encrypted['ciphertext'])
    print(f"{encryptedBytes} == {cypherBytes[:len(encryptedBytes)]}")
    if encryptedBytes == cypherBytes[0:len(encryptedBytes)]:
        print(f"Matched: {encryptedBytes[0]} == {cypherBytes[index]} =================.  element index: {index} position in ascii: {palintexIndex}")
        coodeBookk[ciphert] = chr(palintexIndex)
        return True
    else:
        print(f"Not matched: {encryptedBytes[0]} != {cypherBytes[index]} =================.  element index: {index} position in ascii: {palintexIndex}")
    return False
    
        
ciphertext = getEncrypted() #"6093cf1ad76ce223e651104d01aa2bddec07c11e197dcfbb12a328fd768e7eb375227994c89f10e3f26b43719b6a26b643"
ivHex = ciphertext[:32]
ciphertextHex = ciphertext[32:]
ciphertextBytes = bytes.fromhex(ciphertextHex)
print(f"Ciphertext Bytes: {ciphertextBytes}")

coodeBookk = {}
knownPlaintext = "crypto{"

for i in range(1,50):
    for j in range(32, 127):  # Printable ASCII range
        guess = knownPlaintext + chr(j)
        print(f"Trying plaintext: {guess}")
        plaintext = guess.encode().hex()
        
        if checkAndAddToBook(plaintext, ivHex,index=i,cypherBytes=ciphertextBytes,palintexIndex=j):
            knownPlaintext = knownPlaintext + chr(j)
            print(f"Known plaintext so far: {''.join(knownPlaintext)}")
            break
for k, v in coodeBookk.items():
    print(f"{k} -> {v}")
print(knownPlaintext)
#Join the codebook to get the flag
# flag = ""
# for i in range(0, len(ciphertextBytes), 16):
#     block = ciphertextBytes[i:i+16]
#     blockHex = block.hex()
#     if blockHex in coodeBookk:
#         flag += coodeBookk[blockHex]
#     else:
#         print(f"Block not found in codebook: {blockHex}")
#         flag += "??"

# plaintext = b"r"
# plaintext = plaintext.hex()
# res = encrypt(plaintext, ivHex)
# print(res)
# print(bytes.fromhex(res['ciphertext']))





