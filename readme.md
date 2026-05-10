# Criptografador RSA - Educacional

Projeto acadêmico desenvolvido para a instituição Centro Paula Souza, com o objetivo de implementar os fundamentos do algoritmo de criptografia assimétrica RSA. O sistema cumpre os requisitos de desenvolvimento de software educacional, com manipulação de inteiros grandes e sem o uso de bibliotecas RSA prontas.

O sistema é estritamente dividido em dois módulos independentes que devem ser executados separadamente, não possuindo um único recurso centralizador.

## Integrantes e Divisão de Tarefas

* **Gabriel Reis de Souza**: Desenvolvimento da lógica central (aritmética modular) e arquitetura do gerador de chaves.
* **Davi Cirilo**: Desenvolvimento do **Módulo A** (conversão de string para inteiros grandes e interface de criptografia).
* **Rodrigo de Azevedo**: Desenvolvimento do **Módulo B** (reconstrução de bytes para UTF-8 e interface de decifragem).
* **Daniel Fredi**: Implementação das validações matemáticas, integração da biblioteca `sympy` e testes de mesa.

---

##  Arquitetura e Explicação dos Módulos

O projeto foi construído para demonstrar cada etapa da matemática criptográfica. A seguir, o detalhamento do funcionamento de cada módulo.

### Módulo A - Geração de Chaves e Criptografia (`criptografar.py`)
Este módulo é responsável por preparar o terreno (chaves) e ofuscar a mensagem original. Ele opera nas seguintes etapas lógicas:

1. **Escolha/Geração e Validação de Primos**: O usuário pode inserir os primos `p` e `q` manualmente (validados via `sympy.isprime`) ou solicitar a geração de primos criptograficamente seguros de 1024 bits (via `sympy.randprime`). O sistema rejeita entradas não-primas ou repetidas.
2. **Geração do Par de Chaves**: 
   * Calcula-se o módulo $n = p \times q$.
   * Calcula-se a Função Totiente de Euler $\phi(n) = (p-1) \times (q-1)$.
   * Define-se o expoente público $e$ (geralmente 65537) garantindo que seja coprimo de $\phi(n)$.
   * Calcula-se o inverso multiplicativo $d$, onde $(d \times e) \pmod{\phi(n)} = 1$.
3. **Conversão de Dados**: Como o RSA puro só criptografa números, a mensagem de texto claro é codificada em UTF-8 e transformada em um Inteiro Grande (Big Integer) contínuo.
4. **Cifragem e Persistência**: Aplica-se a fórmula $C = M^e \pmod n$. O número gigantesco resultante (cifra) é gravado no arquivo de saída `.rsa`.

### Módulo B - Decifragem (`decifrador.py`)
Este módulo atua de forma independente para reverter o processo criptográfico, exigindo apenas a cifra e a chave privada do usuário.

1. **Leitura da Cifra**: O script lê o conteúdo do arquivo `.rsa`, tratando-o novamente como um Inteiro Grande.
2. **Exponenciação Modular (Decifragem)**: O usuário fornece a Chave Privada $(n, d)$. O sistema aplica a fórmula de decifragem $M = C^d \pmod n$. Devido ao tamanho dos números (especialmente `d`), esta é a etapa computacionalmente mais pesada.
3. **Reconstrução do Texto (UTF-8)**: O número resultante da conta matemática equivale exatamente aos bytes originais da mensagem. O sistema calcula o tamanho em bits desse número, o converte de volta para um array de bytes e, por fim, o decodifica usando UTF-8, revelando a mensagem em texto claro na tela.

---

## Declaração de Autoria e Integridade Acadêmica
Declaramos que o código-fonte central do algoritmo RSA (cálculo de $n$, função totiente, exponenciação modular e inverso multiplicativo) **é inteiramente autoral**. 

Nenhuma implementação pronta de RSA (como PyCryptodome ou biblioteca rsa) foi utilizada, seguindo rigorosamente as diretrizes de integridade do edital.

**Bibliotecas de suporte permitidas utilizadas (com citação)**:
* **`sympy`**: Utilizada **exclusivamente** para utilidades matemáticas permitidas. Especificamente para a validação matemática de primalidade (`isprime`) e a geração de primos criptograficamente seguros (`randprime`).
* **`math`**: Biblioteca nativa do Python, utilizada apenas para o cálculo do Máximo Divisor Comum (`math.gcd`).

## Pré-requisitos e Instalação

1.  Certifique-se de ter o Python 3.8 ou superior instalado.
2.  Instale as dependências matemáticas necessárias utilizando o arquivo `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```

## Como Executar

### Executando o Módulo A
```bash
python criptografar.py

Siga as instruções na tela para gerar as chaves, inserir a mensagem e gerar o arquivo mensagem_cifrada.rsa.
```
### Executando o Módulo B
```Bash

python decifrador.py

Forneça os dados da chave privada e o nome do arquivo para recuperar a mensagem original.