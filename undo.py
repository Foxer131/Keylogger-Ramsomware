from cryptography.fernet import Fernet
import os

def carregarChave():
    return open("chave.key", "rb").read()

def descriptografar(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
        dadosDescriptografados = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dadosDescriptografados)


def encontrarArquivos(diretorio):
    lista  = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "ransom.py" and not nome.endswith(".key"):
                lista.append(caminho)
    return lista

if __name__ == "__main__":
    chave = carregarChave()
    arquivos = encontrarArquivos("testFiles")
    for arquivo in arquivos:
        descriptografar(arquivo, chave)
