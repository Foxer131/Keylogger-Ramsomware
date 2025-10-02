# Keylogger-Ransomware

**Aviso: Este repositório é estritamente para fins educacionais. O uso indevido desses scripts é de sua inteira responsabilidade.**

## Sobre o Projeto

Este repositório contém exemplos práticos de um Keylogger e um Ransomware desenvolvidos em Python. O objetivo principal é o estudo e a compreensão de como essas ferramentas funcionam, a fim de aprimorar o conhecimento em segurança da informação e cibersegurança.

## Ferramentas

### Keylogger

O `keylogger.py` é um script que captura e registra as teclas pressionadas no teclado em um arquivo de log.

#### Como funciona?

O script utiliza a biblioteca `pynput` para monitorar os eventos do teclado. Todas as teclas pressionadas são salvas no arquivo `log.txt`. Teclas especiais como `Shift`, `Ctrl` e `Alt` são ignoradas para manter o log limpo.

#### Como usar em um ambiente controlado

1.  **Instale a dependência:**
    ```bash
    pip install pynput
    ```
2.  **Execute o script:**
    ```bash
    python keylogger.py
    ```
3.  Para parar a execução, feche o terminal ou interrompa o processo (Ctrl+C). As teclas digitadas durante a execução estarão salvas em `log.txt`.

### Ransomware

O `ransom.py` é um script que criptografa arquivos em um diretório específico, e o `undo.py` os descriptografa.

#### Como funciona?

  - **`ransom.py`**:

    1.  Gera uma chave de criptografia única e a salva no arquivo `chave.key`.
    2.  Busca todos os arquivos dentro do diretório `testFiles` (exceto ele mesmo e o arquivo da chave).
    3.  Criptografa o conteúdo de cada arquivo encontrado.
    4.  Cria um arquivo `README.txt` com uma mensagem de "resgate".

  - **`undo.py`**:

    1.  Carrega a chave de criptografia do arquivo `chave.key`.
    2.  Busca todos os arquivos criptografados.
    3.  Descriptografa cada arquivo, restaurando seu conteúdo original.

#### Como usar em um ambiente controlado

**É crucial que você execute estes scripts apenas em um diretório de teste, com arquivos de amostra que não sejam importantes.**

1.  **Instale a dependência:**
    ```bash
    pip install cryptography
    ```
2.  **Prepare o ambiente:**
      * Crie uma pasta chamada `testFiles`.
      * Dentro de `testFiles`, crie alguns arquivos de texto de exemplo (ex: `teste1.txt`, `documento.txt`).
3.  **Execute o script de criptografia:**
    ```bash
    python ransom.py
    ```
      * Após a execução, você notará que os arquivos em `testFiles` foram criptografados e um arquivo `chave.key` foi criado no diretório principal.
4.  **Execute o script de descriptografia:**
    ```bash
    python undo.py
    ```
      * Este script usará a `chave.key` para restaurar os arquivos em `testFiles` ao seu estado original.

**Nota de segurança:** Nunca perca o arquivo `chave.key`, pois sem ele será impossível recuperar os arquivos criptografados.
