import sympy  # Biblioteca para funções matemáticas avançadas, como verificação e geração de primos
import math   # Biblioteca padrão para operações matemáticas, como MDC (mdc = math.gcd)

def gerar_chaves(p, q):
    n = p * q                    # Calcula o módulo 'n', produto dos dois primos
    phi = (p - 1) * (q - 1)     # Calcula a função totiente de Euler: φ(n) = (p-1)(q-1)
    
    # Escolhendo 'e' (coprimo de phi)
    e = 65537                           # Define 'e' como 65537 (valor padrão RSA, primo de Fermat F4)
    if math.gcd(e, phi) != 1:          # Verifica se 'e' e phi são coprimos (MDC == 1)
        e = 3                           # Se não forem, recomeça com o menor candidato válido
        while math.gcd(e, phi) != 1:   # Continua incrementando até achar um 'e' coprimo de phi
            e += 2                      # Incrementa de 2 em 2 para testar apenas números ímpares
            
    # Calculando 'd' (inverso modular) nativamente no Python 3.8+
    d = pow(e, -1, phi)   # Calcula 'd', o inverso modular de 'e' em relação a phi: d * e ≡ 1 (mod phi)
    
    return (n, e), (n, d)   # Retorna a chave pública (n, e) e a chave privada (n, d)

def encrypt(mensagem_int, public_key):
    n, e = public_key                  # Extrai o módulo 'n' e o expoente público 'e' da chave pública
    return pow(mensagem_int, e, n)     # Aplica a cifra RSA: c = m^e mod n

if __name__ == "__main__":
    print("=== MÓDULO A: CRIPTOGRAFAR ===")
    
    # 1. Escolha/Geração de primos 
    while True:   # Loop principal para garantir entradas válidas
        opcao = input("Deseja inserir os primos manualmente (1) ou gerar aleatoriamente (2)? ")   # Solicita a escolha do usuário
        
        if opcao == '1':   # Bloco para inserção manual dos primos
            try:
                p = int(input("Digite o primeiro número primo (p): "))   # Lê e converte 'p' para inteiro
                q = int(input("Digite o segundo número primo (q): "))    # Lê e converte 'q' para inteiro
            except ValueError:                                                              # Captura erro caso o usuário digite algo que não seja número
                print("Erro: Você deve digitar apenas números inteiros. Tente novamente.\n")
                continue   # Volta para o início do while
            
            # Validações obrigatórias
            if not sympy.isprime(p) or not sympy.isprime(q):          # Verifica se ambos os números são primos
                print("Erro: os dois números devem ser primos. Tente de novo.\n")
                continue   # Reinicia o loop pedindo novos valores
            if p == q:                                                  # Garante que os dois primos são distintos
                print("Erro: p e q não podem ser iguais. Tente denovo.\n")
                continue   # Reinicia o loop pedindo novos valores
            
            break   # Se passou por todas as validações, sai do loop!
                
        elif opcao == '2':   # Bloco para geração automática de primos
            print("Gerando primos seguros...")
            p = sympy.randprime(2**1023, 2**1024)   # Gera 'p' aleatório com ~1024 bits (criptograficamente seguro)
            q = sympy.randprime(2**1023, 2**1024)   # Gera 'q' aleatório com ~1024 bits
            while p == q:                            # Garante que os dois primos gerados são diferentes
                q = sympy.randprime(2**1023, 2**1024)   # Regera 'q' até ser diferente de 'p'
                
            break   # Sai do loop
            
        else:   # Caso o usuário digite uma opção que não seja 1 nem 2
            print("Opção inválida. Por favor, digite 1 ou 2.\n")

    # 2. Geração de chaves
    chave_publica, chave_privada = gerar_chaves(p, q)   # Gera o par de chaves RSA a partir dos primos
    n, e = chave_publica                                 # Extrai os componentes da chave pública
    _, d = chave_privada                                 # Extrai 'd' da chave privada (ignora 'n' com _)
    
    print("\n--- CHAVES GERADAS ---")
    print(f"Chave Pública (n, e):\n n = {n}\n e = {e}")    # Exibe a chave pública
    print(f"Chave Privada (n, d):\n n = {n}\n d = {d}\n")  # Exibe a chave privada
    print("GUARDE SUA CHAVE PRIVADA PARA DECIFRAR A MENSAGEM!\n")   # Aviso ao usuário

    # 3. Criptografia
    while True:   # Loop para garantir que a mensagem caiba no módulo 'n'
        mensagem = input("Digite a mensagem para criptografar: ")                        # Lê a mensagem em texto plano
        mensagem_convertida = int.from_bytes(mensagem.encode('utf-8'), 'big')           # Converte a string para bytes UTF-8 e depois para inteiro (big-endian)
        if mensagem_convertida >= n:                                                     # Verifica se o inteiro da mensagem é menor que 'n' (requisito RSA)
            print(f"Erro: A mensagem é grande demais. Tente uma mensagem menor.\n")
            continue   # Pede a mensagem novamente
        break   # Sai do loop se a mensagem couber no 'n'

    cifra = encrypt(mensagem_convertida, chave_publica)   # Criptografa a mensagem convertida usando a chave pública
    
    # 4. Saída em arquivo (.rsa)
    nome_arquivo = "mensagem_cifrada.rsa"          # Define o nome do arquivo de saída
    with open(nome_arquivo, "w") as f:             # Abre (ou cria) o arquivo para escrita
        f.write(str(cifra))                        # Escreve o valor da cifra como string no arquivo
        
    print(f"\nSucesso! Mensagem criptografada e salva no arquivo '{nome_arquivo}'.")   # Confirma ao usuário que o processo foi concluído
