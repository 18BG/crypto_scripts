#PART 1
# ord(char) : Obtient le code ASCII du caractère.
# chr(...) : Convertit le code ASCII de retour en caractère.
# ''.join(...) : Assemble tous les caractères en une seule chaîne.
# strin = 'label'
# new_string = ''.join(chr(ord(text)^13) for text in strin)

# print(new_string)



#PART 2
# KEY1 = a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313
# KEY2 ^ KEY1 = 37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e
# KEY2 ^ KEY3 = c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1
# FLAG ^ KEY1 ^ KEY3 ^ KEY2 = 04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf
# FLAG  = 04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf ^ KEY1 ^ KEY3 ^ KEY2
#++++++++++++++++++++++++++++++++++sloution below
KEY1 = bytes.fromhex('a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313')
C1 = bytes.fromhex('37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e')
C2 = bytes.fromhex('c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1')
C3 = bytes.fromhex('04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf')

# KEY2 = bytes(a ^ b for a,b in zip(KEY1, C1))
# KEY3 = bytes(s ^ t for s, t in zip(KEY2,C2))
# #Flag
# f1 = bytes(a ^b for a,b in zip(C3,KEY1))
# f2 = bytes(a^b for a,b in zip(f1,KEY3))
# f3  = bytes(a^b for a,b in zip(f2,KEY2))
# FLAG = f3.decode('ascii')
# print(FLAG)
#PART 3
# hexcarac='0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104'
# bytesdata = bytes.fromhex(hexcarac)
# for key in range(0, 256):  # ASCII imprimables
#     key_byte = bytes([key])
#     print(key_byte)
# def xor_with_bytes(secret):
#     return bytes(a ^ secret for a in bytesdata)
# for secret in range(256):
#     decrypt = xor_with_bytes(secret=secret)
#     try:
#         decoded = decrypt.decode("ascii")
#         if(decoded[0]=='c'):
#             print(decoded)
#             print(f"{secret}------------------")
#     except UnicodeDecodeError:
#         continue
#PART 4 flag format use
# Encrypted message as hex bytes

# encrypted_bytes=bytes.fromhex('0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104')

# #known_plaintext="crypto{\myXORkey_y0u_Kqw7caIE@6bktu6zrh\F9I"
# known_plaintext = "myXORkeymyXORkeymyXORkeymyXORkeymyXORkeymyXORkey"
# print(len(known_plaintext))
# encrypted_bytes_first_five = encrypted_bytes[:len(known_plaintext)]

# # Known part of the flag format "flag{"



# # XOR each byte of the encrypted message with the corresponding "flag{" character to get the key
# key_guess = bytes([b ^ ord(known_plaintext[i]) for i, b in enumerate(encrypted_bytes_first_five)])

# # Convert the key guess to a readable form
# key_guess_hex = [hex(k) for k in key_guess]
# print(key_guess.decode('ascii'))


