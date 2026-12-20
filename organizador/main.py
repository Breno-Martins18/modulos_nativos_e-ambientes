
import os

# Variáveis

folder = "downloads"

# lista de pastas que vamos precisar

file_types = {
    "images": [".jpg", ".png", ".gif"],
    "docs": [".txt", ".doc", ".csv", ".pdf"],
    "videos": [".mp4", ".mov"],
    "softwaer": [".zip", ".iso", ".torrent", ".exe"],
    "others": []
}

# Criar as pastas que vamos precisar
for folder_name in file_types:
    if os.path.exists(os.path.join(folder, folder_name)) == False:
        os.mkdir(os.path.join(folder, folder_name))

# Mover os arquivos para as pastas
list = os.listdir(folder)
for file in list:
    if os.path.isfile(os.path.join(folder, file)):
        pass