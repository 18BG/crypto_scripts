#data = '63727970746f7b596f755f77696c6c5f62655f776f726b696e675f776974685f6865785f737472696e67735f615f6c6f747d'
#clair = bytes.fromhex(data)
#print(clair)
#5
# import base64
# import binascii
# hex_string = '72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf'
# bytes_encode = binascii.unhexlify(hex_string)
# encodeb64 = base64.b64encode(bytes_encode)
# print(encodeb64)


# Conversion en base 16, une autre alternative a hex()
#nombre_hexadecimal = format(nombre_decimal_b10, 'x')
#toHexBytes = 


from Crypto.Util.number import *

# nombre_decimal_b10 = 11515195063862318899931685488813747395775516287289682636499965282714637259206269
# tob16 = hex(nombre_decimal_b10)[2:]#conversion du decimal en base64 avec retrait du prefix 0x aevc [p2:] 
# hex_bytes = bytes.fromhex(tob16)#conversion de l'hexa base 16 en octets hexa
# ascitext = hex_bytes.decode('ascii')#decodage de l'ascii
# print(f"Texte : {ascitext}")

print("c1 =", pow(1, 1,5))