# Estudo de Cifras de Bloco e Modos de Operação: AES (ECB vs. CBC vs. GCM)

Este repositório contém um estudo prático e teórico sobre **Cifras de Bloco** focado no algoritmo **AES (Advanced Encryption Standard)** e na análise de seus diferentes **Modos de Operação** (`ECB`, `CBC` e `GCM`).

O objetivo principal é demonstrar na prática por que o modo **ECB** é considerado inseguro para a maioria dos cenários reais devido ao **vazamento de padrões estruturais**, enquanto os modos **CBC** e **GCM** resolvem esse problema através de encadeamento, Vetor de Inicialização (IV) e autenticação de dados.

---

## 📌 Conceitos Fundamentais

### 1. Criptografia Simétrica e Chave Compartilhada
A criptografia simétrica utiliza uma **única chave secreta** tanto para cifrar quanto para decifrar dados. Para garantir a confidencialidade, essa chave deve ser mantida em sigilo absoluto entre as partes comunicantes.

### 2. O Algoritmo AES (Advanced Encryption Standard)
O AES é uma cifra de bloco simétrica que opera em blocos de tamanho fixo:
* **Tamanho do Bloco:** Sempre **128 bits (16 bytes)**.
* **Tamanhos de Chave Suportados:** 128, 192 ou 256 bits.
* **Segurança:** O AES-256 possui um espaço de chaves de $2^{256}$ combinações, tornando qualquer tentativa de ataque por força bruta matematicamente inviável com o hardware atual.

---

## ⚙️ Modos de Operação Comparados

Como arquivos reais possuem megabytes ou gigabytes, a mensagem precisa ser dividida em múltiplos blocos de 128 bits. A forma como esses blocos são processados define o **Modo de Operação**:

| Modo de Operação | Mecanismo Principal | Padrões Preservados? | Uso Recomendado |
| :--- | :--- | :---: | :--- |
| **ECB** (*Electronic Codebook*) | Cifra cada bloco de forma isolada e independente. | **Sim (Inseguro)** | Quase nunca. Não deve ser usado para arquivos estruturados. |
| **CBC** (*Cipher Block Chaining*) | Aplica XOR com o bloco cifrado anterior; usa Vetor de Inicialização (IV). | **Não** | Cifragem geral de dados (requer controle de integridade separado). |
| **GCM** (*Galois/Counter Mode*) | Funciona como cifra de fluxo via contador; gera tag de autenticação (AEAD). | **Não** | Padrão moderno da Web (TLS/HTTPS). Alta performance e integridade. |

---

## 🖼️ Demonstração Prática: O Efeito Tux em BMP

Para evidenciar o vazamento de padrão no modo **ECB**, o projeto utiliza imagens no formato **BMP (Bitmap)**. 

### O Truque do Cabeçalho BMP
Um arquivo BMP é composto por:
1. **Cabeçalho (Header):** Os primeiros 54 bytes contêm os metadados do arquivo (largura, altura, profundidade de cor).
2. **Payload:** Os bytes restantes contêm os dados brutos dos pixels.

Ao cifrar **apenas os pixels** e manter os 54 bytes do cabeçalho intactos, o arquivo permanece válido para leitura no sistema operacional.

### Resultado Esperado
* **Imagem Original:** Forma geométrica bem definida em preto e branco.
* **Resultado em ECB:** A silhueta da imagem continua visível porque blocos de pixels idênticos geram blocos cifrados idênticos.
* **Resultado em CBC:** A imagem vira um ruído completamente aleatório ("estática"), provando que o IV e o encadeamento eliminaram os padrões.

---

## 🚀 Como Executar o Projeto

### Pré-requisitos
Certifique-se de ter o Python 3 instalado juntamente com as bibliotecas necessárias:

```bash
pip install pycryptodome pillow
```

## ▶️ Executando

- Coloque uma imagem PNG em `img/image.png`.
- Execute o script principal:

```bash
python main.py
```

- Saída: os arquivos gerados estarão em `img/` — `img_cifrada_ecb.bmp` e `img_cifrada_cbc.bmp`.