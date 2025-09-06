# J"ai commencé a envoyé des caractere au serveurs comme a,b c etc pour voir la sortie , 
# c'etait plutot cool, mais par exemple a donnais 00 , b 01, ab => 0001,.
# Mais j'ai remarquer, lorsque les caractere se suivent, comme par exemple abc ,
# le cryptage est juste la concatenation du cipher
# de chaque caracetere mais par exemple cab donne tout autre chose qui n'est pas la concatenation 
# du ciphere des different caractere.
# le flag crypte etait :  052c01be88c7f52cbdc3c084c7b1313828034370034dd13778342dff
# Vu qu'on connait le format du flag qui flag{, j'ai rentre ca et ca m'a donne 052c01be,
# Donc fallait trouver caractere par caratere dont leur cipher est dans le ciphere donné.
# mais ca fonctionnait pas ainsi , par exmple, fl est 052c0, mais fla => 14sddkmd,
# c'est bizzare , j'ai vite compris que c'etais codé deux a deux, 
# Le texte crypté donné commence par 05,si je donne des caracteres pair apres flag{ , leur formats cryptés
# commence par 05 et si c'est impaire Ça  commence par 14.
# Donc il fallait essayé que deux a deux ou 4 a 4, mais souvent j'ai eu des soucis avec plus de deux caracteres,
# j'ai donc continuer avec deux a deux,=. C'est a dire apres le format du flag{, je dois mettre deux append deux autres 
# caractere pour preserver le 05 ou 005 au debut du cipher.
# Meme avec 2 a 2, souvent j'ai obtenu  au debut 005 

# Donc du coup ce qu'il faut savoir c'est que si j'ai flag{ qui donne  052c01be et que j'ajoute Im, le format crypté
# n'est pas forcement le cipher de flag{ plus celui de Im, le cryptage depend de l'ensemble du plaintext

# regarder le code vous surement comprendre comment ca s'est passe, et si vous comprenez pas quelques choses, demandez moi , je vais expliquer

# root@system~$% nc 54.85.45.101 8003 
# a
# 00%     
# root@system~$% nc 54.85.45.101 8003
# b
# 01%     
# root@system~$% nc 54.85.45.101 8003
# c
# 02% 
# root@system~$% nc 54.85.45.101 8003
# }
# 3f% 
# root@system~$% nc 54.85.45.101 8003
# {
# 3e%
# root@system~$% nc 54.85.45.101 8003
# 00
# 0d34%
# root@system~$% nc 54.85.45.101 8003
# 00%
# Invalid character: %
# root@system~$% nc 54.85.45.101 8003
# 0
# 34%
# root@system~$% nc 54.85.45.101 8003
# a
# 00%
# root@system~$% nc 54.85.45.101 8003
# b
# 01%
# root@system~$% nc 54.85.45.101 8003
# ab
# 0001%
# root@system~$% nc 54.85.45.101 8003
# c
# 02%
# root@system~$% nc 54.85.45.101 8003
# abc
# 000042%
# root@system~$% 
#
import socket

HOST = "54.85.45.101"
PORT = 8003


def send_tex(text):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.sendall(text.encode())
        response = s.recv(1024).decode()
    return response


#      procesus de decryptageje suis allé deux a deux comme je l'ai dit j'ai pas pu automatiser ca, il fallait tous les couples des 65 carateres valide du serveur append au flag courant, si son ciphere est dans le cipher du 
#      du ciphere donné on a joute cela premanament au flag

#052c01be88c7f52cbdc3c084c7b1313828034370034dd13778342
#052c01be88c7f52cbdc3c084c7b1313828034370034dd13778342dff
#flag{ => 052c01be
#flag{Im => 052c01be88
#flag{ImF1 => 052c01be88c7f5
#flag{ImF1ll => 0052c01be88c7f52cb
#flag{ImF1ll3d => 052c01be88c7f52cbdc3
#flag{ImF1ll3dWi =>> 0052c01be88c7f52cbdc3c08
#flag{ImF1ll3dWith  ==>> 052c01be88c7f52cbdc3c084c7
#flag{ImF1ll3dWithSt ==>> 0052c01be88c7f52cbdc3c084c7b13
#flag{ImF1ll3dWithSte4 ==> 052c01be88c7f52cbdc3c084c7b13138
#flag{ImF1ll3dWithSte4ka =>> 0052c01be88c7f52cbdc3c084c7b13138280
#flag{ImF1ll3dWithSte4kand =>  052c01be88c7f52cbdc3c084c7b13138280343
#flag{ImF1ll3dWithSte4kandCa => 0052c01be88c7f52cbdc3c084c7b13138280343700
#flag{ImF1ll3dWithSte4kandCann => 052c01be88c7f52cbdc3c084c7b1313828034370034d
#flag{ImF1ll3dWithSte4kandCann0t => 0052c01be88c7f52cbdc3c084c7b1313828034370034dd13
#flag{ImF1ll3dWithSte4kandCann0tD4 => 052c01be88c7f52cbdc3c084c7b1313828034370034dd13778
#flag{ImF1ll3dWithSte4kandCann0tD4nc => 0052c01be88c7f52cbdc3c084c7b1313828034370034dd13778342
#flag{ImF1ll3dWithSte4kandCann0tD4nc3}=> 052c01be88c7f52cbdc3c084c7b1313828034370034dd13778342dff

known_start = "flag{ImF1ll3dWithSte4kandCann0tD4nc"  # je suis parti de flag{, et chaque fois que je trouve deux autre caractere et je vien l'ajouter

 #cette variable valide est l'ensemle des caratere que le serveur accepte d'encoder, je l'ai eu en faisant un codebook, en envoyant l'envoyant l'ensembe des caractere de 32 a 127, et si le message du retour du serveur ne 
 # contient pas <<Invalid>> je le met dans la liste, puis apres j'ai fait print de cette liste et j'ai copié collé ici
valide = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '{', '}']
# v1 et v2 etait pour souvent rendre rapide dans certains cas, donc ils sont pas utilisé dans tous les cas, et je les changes manuellement selon les besoins tout au cour du decryptage du flag
v2 = ['3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '{', '}']

v1 =  [ 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '{', '}']
found = False
for i in valide:
    for j in valide:
        car = i + j
        tosend = known_start + car + "\n"
       # print(tosend)
        response = send_tex(tosend)
        if "Invalid" in response: 
            break
        #d Ici aussi je suis partie de 052c01be qui est le format crypté de flag{
        if "052c01be88c7f52cbdc3c084c7b1313828034370034dd13778342dff" in response:
            print("+"*40)
            print(f"Partie trouvée avec '{tosend}': {response}")
            found = True 
            break
        else:
            print(f"Test '{tosend}' -> Réponse: {response}")
    if found:
        break


# ce code a été utilisé pour avoir les caraceteres validé par le serveur 
# numb = 0
# mak = []
# for i in range(32,127):
#     car = chr(i) 
#     print(f"========{i}=======")
#     tosend =  car + "\n"
#     print(tosend)
#     response = send_text(tosend)
#     if "Invalid" in response:
#         continue
#     else:
#         numb += 1
#         mak.append(car)
#         print(f"Test '{tosend}' -> Réponse: {response}")
# print(f"{numb} caracetre valide")
# print(mak)