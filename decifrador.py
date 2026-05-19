def decrypt(cifra, private_key):
    n, d = private_key          # Extrai o módulo 'n' e o expoente privado 'd' da chave privada
    # A matemática pura: M = C^d mod n
    return pow(cifra, d, n)     # Aplica a decifragem RSA: m = c^d mod n

if __name__ == "__main__":
    print("=== MÓDULO B: DECIFRAR ===")
    
    try:
        # 1. Leitura da Chave Privada
        n = int(input("Digite o módulo 'n' da chave privada: "))    # Lê e converte 'n' para inteiro
        d = int(input("Digite o expoente 'd' da chave privada: "))  # Lê e converte 'd' para inteiro
        chave_privada = (n, d)                                       # Monta a tupla da chave privada
        
        # 2. Leitura do arquivo .rsa
        nome_arquivo = input("Digite o nome do arquivo cifrado (ex: mensagem_cifrada.rsa): ")   # Solicita o nome do arquivo que contém a cifra
        with open(nome_arquivo, "r") as f:                                                       # Abre o arquivo para leitura
            cifra = int(f.read().strip())                                                        # Lê o conteúdo, remove espaços/quebras de linha e converte para inteiro
            
        print("\nProcessando decifragem (isso pode levar alguns segundos dependendo do tamanho de 'd')...")   # Avisa o usuário que a operação pode demorar para chaves grandes
        
        # 3. Processamento Matemático
        mensagem_int = decrypt(cifra, chave_privada)   # Decifra a cifra usando a chave privada, obtendo o inteiro original da mensagem
        
        # 4. Conversão para Texto (UTF-8)
        bytes_mensagem = mensagem_int.to_bytes((mensagem_int.bit_length() + 7) // 8, 'big')   # Converte o inteiro de volta para bytes (tamanho calculado pelo número de bits, arredondado para cima)
        texto_claro = bytes_mensagem.decode('utf-8')                                           # Decodifica os bytes para texto usando UTF-8
        
        print("\n--- RESULTADO ---")
        print(f"Mensagem original: {texto_claro}")   # Exibe a mensagem decifrada ao usuário
        print("-----------------")
        
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo}' não foi encontrado.")                                        # Disparado quando o arquivo .rsa informado não existe no caminho especificado
    except ValueError:
        print("Erro: As chaves e a cifra devem ser números inteiros válidos.")                                # Disparado quando a conversão para int falha, ou seja, o usuário digitou algo que não é número
    except UnicodeDecodeError:
        print("Erro: Falha ao decodificar. A chave privada está incorreta ou o arquivo foi corrompido.")      # Disparado quando os bytes resultantes da decifragem não formam um texto UTF-8 válido, indicando chave errada ou arquivo corrompido
    except Exception as erro:
        print(f"Erro inesperado: {erro}")                                                                     # Captura qualquer outro erro não previsto e exibe sua mensagem
