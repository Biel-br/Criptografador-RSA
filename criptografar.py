import sympy
import math

def gerar_chaves(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)
    
    # Escolhendo 'e' (coprimo de phi)
    e = 65537
    if math.gcd(e, phi) != 1:
        e = 3
        while math.gcd(e, phi) != 1:
            e += 2
            
    # Calculando 'd' (inverso modular) nativamente no Python 3.8+
    d = pow(e, -1, phi)
    
    return (n, e), (n, d)

def encrypt(mensagem_int, public_key):
    n, e = public_key
    return pow(mensagem_int, e, n)

if __name__ == "__main__":
    print("=== MÓDULO A: CRIPTOGRAFAR ===")
    
    # 1. Escolha/Geração de primos 
    while True:
        opcao = input("Deseja inserir os primos manualmente (1) ou gerar aleatoriamente (2)? ")
        
        if opcao == '1':
            try:
                p = int(input("Digite o primeiro número primo (p): "))
                q = int(input("Digite o segundo número primo (q): "))
            except ValueError:
                print("Erro: Você deve digitar apenas números inteiros. Tente novamente.\n")
                continue # Volta para o início do while
            
            # Validações obrigatórias
            if not sympy.isprime(p) or not sympy.isprime(q):
                print("Erro: os dois números devem ser primos. Tente de novo.\n")
                continue
            if p == q:
                print("Erro: p e q não podem ser iguais. Tente denovo.\n")
                continue
            
            break # Se passou por todas as validações, sai do loop!
                
        elif opcao == '2':
            print("Gerando primos seguros...")
            p = sympy.randprime(2**1023, 2**1024)
            q = sympy.randprime(2**1023, 2**1024)
            while p == q:
                q = sympy.randprime(2**1023, 2**1024)
                
            break # Sai do loop
            
        else:
            print("Opção inválida. Por favor, digite 1 ou 2.\n")

    # 2. Geração de chaves
    chave_publica, chave_privada = gerar_chaves(p, q)
    n, e = chave_publica
    _, d = chave_privada
    
    print("\n--- CHAVES GERADAS ---")
    print(f"Chave Pública (n, e):\n n = {n}\n e = {e}")
    print(f"Chave Privada (n, d):\n n = {n}\n d = {d}\n")
    print("GUARDE SUA CHAVE PRIVADA PARA DECIFRAR A MENSAGEM!\n")

    # 3. Criptografia
    while True:
        mensagem = input("Digite a mensagem para criptografar: ")
        mensagem_convertida = int.from_bytes(mensagem.encode('utf-8'), 'big')

        if mensagem_convertida >= n:
            print(f"Erro: A mensagem é grande demais. Tente uma mensagem menor.\n")
            continue # Pede a mensagem novamente
        break # Sai do loop se a mensagem couber no 'n'

    cifra = encrypt(mensagem_convertida, chave_publica)
    
    # 4. Saída em arquivo (.rsa)
    nome_arquivo = "mensagem_cifrada.rsa"
    with open(nome_arquivo, "w") as f:
        f.write(str(cifra))
        
    print(f"\nSucesso! Mensagem criptografada e salva no arquivo '{nome_arquivo}'.")