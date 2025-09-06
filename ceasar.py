



def rotx(texte,pad):
    tex = []
    for char in texte:
        if 'a' <= char <= 'z':
            
            t = chr(((ord(char) - ord('a'))+ pad)%26 + ord('a'))
            tex.append(t)
        elif 'A'<= char <= 'Z':
            tex.append(chr(((ord(char) - ord('A'))+pad)%26+ord('A')))
        else:
            tex.append(char)
            
    return ''.join(tex)
r = "QGDIWTG HTCITCRT PAEWP HIPBE"

for i in range(0,26):
    print(rotx(r,i))
    
            
            