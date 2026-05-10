def decrypt(cifra, private_key):
    n, d = private_key
    # A matemática pura: M = C^d mod n
    return pow(cifra, d, n)

if __name__ == "__main__":
    print("=== MÓDULO B: DECIFRAR ===")
    
    try:
        # 1. Leitura da Chave Privada
        n = int(input("Digite o módulo 'n' da chave privada: "))
        d = int(input("Digite o expoente 'd' da chave privada: "))
        chave_privada = (n, d)
        
        # 2. Leitura do arquivo .rsa
        nome_arquivo = input("Digite o nome do arquivo cifrado (ex: mensagem_cifrada.rsa): ")
        with open(nome_arquivo, "r") as f:
            cifra = int(f.read().strip())
            
        print("\nProcessando decifragem (isso pode levar alguns segundos dependendo do tamanho de 'd')...")
        
        # 3. Processamento Matemático
        mensagem_int = decrypt(cifra, chave_privada)
        
        # 4. Conversão para Texto (UTF-8)
        bytes_mensagem = mensagem_int.to_bytes((mensagem_int.bit_length() + 7) // 8, 'big')# Converte o inteiro de volta para bytes
        texto_claro = bytes_mensagem.decode('utf-8')# Decodifica os bytes para texto usando UTF-8
        
        print("\n--- RESULTADO ---")
        print(f"Mensagem original: {texto_claro}")
        print("-----------------")
        
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado.")# Verifica se o arquivo existe antes de tentar ler
    except ValueError:
        print("Erro: As chaves e a cifra devem ser números inteiros válidos.")# Verifica se as entradas são inteiros válidos
    except UnicodeDecodeError:
        print("Erro: Falha ao decodificar. A chave privada está incorreta ou o arquivo foi corrompido.")# Verifica se a decodificação UTF-8 foi bem-sucedida, indicando que a chave privada é correta e o arquivo não está corrompido
    except Exception as erro:
        print(f"Erro inesperado: {erro}")