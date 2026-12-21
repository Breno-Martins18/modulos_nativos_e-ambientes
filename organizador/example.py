#COMANDOS PRINCIPAIS DO OS
import os
'''
os.mkdir("") # cria uma pasta
os.rmdir("") # Remove uma pasta

os.unlink("") # Deleta um arquivo
os.listdir("") # Da uma lista de tudo que tem na pasta
os.rename("", "") # Renomear um arquivo


ext = os.path.splitext("teste.txt") # faz uma lista com o nome
#  do arquivo e sua extensão
print(ext[0])

#==================================

frase = input("digite uma frase: ")
teste = frase.split()
print(teste)
#Cria uma lista com cada palavra da frase
#==================================

folder = "downloads"
folder2 = "flamengo"
caminho = os.path.join(folder, folder2) # fala o caminho para um arquivo/pasta
print(caminho)
#==================================

if os.path.exists(caminho) == True: # Verifica se o caminho existe
    print("O caminho existe")
else:
    print("o caminho não existe")
#==================================
'''
