import qrcode
import os

url = input("Insira o URL: ")

img = qrcode.make(url)

home = os.path.expanduser("~")

downloads = os.path.join(home, "Downloads")

nome_base = "Qrcode"
extensao = ".png"
contador = 0

nome_arquivo = os.path.join(downloads, nome_base + extensao)

while os.path.exists(nome_arquivo):
    contador += 1
    nome_arquivo = os.path.join(downloads, f"{nome_base}({contador}){extensao}")
img.save(nome_arquivo)
print("Qrcode criado com sucesso: ", nome_arquivo)