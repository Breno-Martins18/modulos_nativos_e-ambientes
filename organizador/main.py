
import os

# Variáveis
folder = "downloads"
list = os.listdir(folder)

# lista de pastas que vamos precisar

file_types = {
    "images": [".jpg", ".png", ".gif"],
    "docs": [".txt", ".doc", ".csv", ".pdf"],
    "videos": [".mp4", ".mov"],
    "audio": [".mp3"],
    "softwaer": [".zip", ".iso", ".torrent", ".exe"],
    "others": []
}

# funções
def folder_to_move(file):
    ext = os.path.splitext(file)[1]
    for folder_name in file_types:
        for allowed_extension in file_types[folder_name]:
            if allowed_extension == ext:
                return folder_name
            
    return "others"
        

# Criar as pastas que vamos precisar
for folder_name in file_types:
    if os.path.exists(os.path.join(folder, folder_name)) == False:
        os.mkdir(os.path.join(folder, folder_name))

# Mover os arquivos para as pastas
for file in list:
    origin_path = os.path.join(folder, file)
    if os.path.isfile(origin_path):
        destiny_folder = folder_to_move(file)
        destiny_folder = os.path.join(folder, destiny_folder, file)
        os.rename(origin_path, destiny_folder)

        