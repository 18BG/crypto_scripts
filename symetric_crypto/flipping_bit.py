from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import os

# Supposons que vous avez récupéré ces données à partir de l'endpoint /flipping_cookie/get_cookie/
cookie_hex = "votre_cookie_chiffré_ici"  # Le cookie chiffré (en hex)
iv_hex = "votre_iv_ici"  # L'IV associé au cookie (en hex)

# Convertir l'IV et le texte chiffré en bytes
iv = bytes.fromhex(iv_hex)
cookie = bytes.fromhex(cookie_hex)

# Le texte clair que nous voulons manipuler : remplacer 'admin=False' par 'admin=True'
target = b"admin=False"
replacement = b"admin=True"

# Trouver la position de 'admin=False' dans le texte déchiffré
# Ce sera le texte déchiffré après l'opération XOR avec l'IV
def decrypt_cookie(cookie, iv, key):
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = unpad(cipher.decrypt(cookie), 16)
    return decrypted

# Utiliser l'IV et le cookie chiffré pour déchiffrer le texte
# Notez que vous n'avez pas la clé, mais cela vous aidera à localiser les parties du texte
key = b"cle_inconnue"  # Vous n'avez pas la clé, mais on suppose que vous pouvez deviner la structure

decrypted_cookie = decrypt_cookie(cookie, iv, key)

# Manipuler l'IV pour flipper la valeur de 'admin=False' en 'admin=True'
# Cela implique de calculer la différence XOR entre 'admin=False' et 'admin=True'
xor_difference = bytearray(a ^ b for a, b in zip(target, replacement))

# Appliquer le XOR à l'IV pour provoquer cette modification lors du déchiffrement
modified_iv = bytearray(iv)
for i in range(len(xor_difference)):
    modified_iv[i] ^= xor_difference[i]

# Convertir l'IV modifié en hexadécimal
modified_iv_hex = bytes(modified_iv).hex()

# Envoyer la requête à l'endpoint avec le cookie et l'IV modifié
print(f"Cookie modifié : {cookie_hex}")
print(f"IV modifié : {modified_iv_hex}")




# Ce que fait ce code :
# Déchiffre le cookie : La fonction decrypt_cookie vous montre comment vous pourriez déchiffrer le cookie, bien que vous n'ayez pas accès à la clé. L'objectif est de vous aider à comprendre où se trouve la chaîne admin=False et comment l'utiliser dans la suite.
# Effectue un XOR entre admin=False et admin=True : Cette étape calcule la différence bit à bit entre admin=False et admin=True. Cette différence est ce que vous devrez appliquer sur l'IV pour manipuler le texte déchiffré.
# Applique cette différence au IV : L'idée ici est de manipuler l'IV pour que lors du déchiffrement, il génère un résultat qui a la chaîne admin=True au lieu de admin=False.
# Obtenez le cookie modifié et l'IV modifié : Le résultat sera le cookie avec l'IV modifié, que vous pourrez envoyer à l'endpoint /flipping_cookie/check_admin/<cookie>/<iv>/.
