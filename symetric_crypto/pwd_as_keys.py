from Crypto.Cipher import AES
import hashlib
import random

with open('words', 'r') as f:
	words = f.read().splitlines()


# My version
def decrypt_flag(encrypted_bytes,KEY):
    cipher = AES.new(KEY, AES.MODE_ECB)
    decrypted = cipher.decrypt(encrypted_bytes)
    
    try:
        return decrypted.decode('utf-8')
    except ValueError as e:
        return None

cipher_h = "c92b7734070205bdf6c0087a751466ec13ae15e6f1bcdd3f3a535ec0f4bbae66" 

cipher_t = bytes.fromhex(cipher_h)

for word in words:
	key = hashlib.md5(word.encode()).digest()

	decrypted = decrypt_flag(cipher_t,key)
	
	if decrypted is not None and decrypted[:3]=="cry":
		print(decrypted)
		break	 

# IA version 
from Crypto.Cipher import AES
import hashlib

# Exemple de ciphertext fourni
ciphertext_hex = "c92b7734070205bdf6c0087a751466ec13ae15e6f1bcdd3f3a535ec0f4bbae66"
ciphertext = bytes.fromhex(ciphertext_hex)

# Liste de mots (en supposant qu'on puisse accéder au fichier ou une partie de la liste ici)
with open("/usr/share/dict/words") as f:
    words = [w.strip() for w in f.readlines()]

# Nous ne savons pas quel mot a été utilisé, donc il nous faut tester tous les mots pour trouver la clé
# Définir la fonction pour déchiffrer
def decrypt_flag(ciphertext, word_list):
    for keyword in word_list:
        # Générer la clé à partir du mot de passe
        key = hashlib.md5(keyword.encode()).digest()
        
        # Initialiser le chiffrement AES en mode ECB
        cipher = AES.new(key, AES.MODE_ECB)
        
        try:
            # Décrypter le texte chiffré
            decrypted = cipher.decrypt(ciphertext)
            
            # Si le texte déchiffré semble correct (nous vérifions en l'ayant converti en chaîne)
            # Nous devons supposer qu'il s'agit d'un padding correct
            decrypted_text = decrypted.rstrip(b"\0").decode('utf-8', errors='ignore')
            print(f"Keyword: {keyword}, Decrypted: {decrypted_text}")
            
            # Si le texte semble raisonnable (par exemple, il contient la clé ou un autre motif connu)
            # Vous pouvez tester si le texte déchiffré correspond à un texte valide.
            if decrypted_text:
                return decrypted_text
        except ValueError as e:
            continue  # Si une erreur de décryptage se produit, essayer le mot suivant

    return "No valid decryption found."

# Appeler la fonction de décryptage
decrypted_text = decrypt_flag(ciphertext, words)
print("Decrypted flag:", decrypted_text)

