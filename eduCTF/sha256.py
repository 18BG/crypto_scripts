import socket, binascii

HOST, PORT = "35.242.223.46", 32583
def encrypt_block(plaintext):
    # padding PKCS#7
    pad_len = 16 - (len(plaintext) % 16)
    msg = plaintext + bytes([pad_len])*pad_len
    with socket.create_connection((HOST, PORT)) as s:
        print("receiving")
        s.recv(1024)
        print("sending")
        s.send(msg.hex().encode()+b"\n")
        print("Response")
        data = s.recv(1024).strip()
    return data.decode()           # hex du chiffré

# charger wordlist
with open("words.txt") as f:
    words = [w.strip() for w in f if len(w.strip())<=16]
# chiffrés cibles
targets = set(open("ctr.txt").read().split())

mapping = {}
for w in words:
    c = encrypt_block(w.encode())
    if c in targets:
        mapping[c] = w
        print(f"{c} → {w}")
# mapping contient alors toutes vos paires chiffré→clair
print("finally")
print(f"Mapping {mapping}")
