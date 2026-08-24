# Guia Prático: Demonstração de Vazamento de Padrão (AES ECB vs. CBC)

Este documento descreve como estruturar uma demonstração prática em Python para evidenciar o vazamento de padrões estruturais no modo de operação **ECB (Electronic Codebook)** em comparação ao modo **CBC (Cipher Block Chaining)** ao cifrar arquivos de imagem.

---

## 1. Bibliotecas Necessárias

Para implementar a demonstração, são necessárias duas bibliotecas principais:

* **`PyCryptodome` (Criptografia):**
  * **Finalidade:** Implementação nativa dos algoritmos criptográficos e modos de operação (`AES.MODE_ECB` e `AES.MODE_CBC`), além de utilitários para aplicação de *padding* (PKCS#7).
  * **Instalação:** `pip install pycryptodome`

* **`Pillow` / PIL (Manipulação de Imagem):**
  * **Finalidade:** Criação e salvamento de imagens de teste com alto contraste geométrico no formato **BMP**.
  * **Instalação:** `pip install pillow`

---

## 2. Por que utilizar o Formato BMP?

Para que o arquivo cifrado possa ser aberto por um visualizador de imagens padrão sem corromper o arquivo, utiliza-se o formato **BMP (Bitmap)**.

O arquivo BMP possui uma estrutura binária simples:
1. **Cabeçalho (*Header* - primeiros 54 bytes):** Contém os metadados necessários para o sistema operacional ler a imagem (dimensões, profundidade de cor e formato).
2. **Dados dos Pixels (*Payload*):** A sequência bruta de bytes que define a cor de cada pixel.

> **Estratégia de Cifragem:** O script deve **preservar os primeiros 54 bytes intactos** (cabeçalho) e aplicar a cifragem **apenas sobre os dados dos pixels**. Se o cabeçalho for cifrado, a imagem se tornará um arquivo corrompido e ilegível.

---

## 3. Roteiro de Implementação do Script

O fluxo de execução do código deve seguir as seguintes etapas:

1. **Geração da Imagem de Teste:**
   * Criar uma imagem simples contendo formas geométricas sólidas (ex.: um quadrado preto com um círculo branco no centro).
   * Salvar a imagem no formato `.bmp`.

2. **Leitura Binária e Separação de Blocos:**
   * Abrir o arquivo `.bmp` no modo de leitura binária (`rb`).
   * Separar o conteúdo em duas variáveis:
     * `header = data[:54]`
     * `pixel_data = data[54:]`

3. **Aplicação de Padding:**
   * Garantir que o tamanho de `pixel_data` seja um múltiplo exato de 16 bytes (128 bits), aplicando o preenchimento via `pad(pixel_data, 16)`.

4. **Cifragem e Montagem:**
   * **Modo ECB:** Cifrar o bloco de pixels com uma chave fixa de 128 bits.
   * **Modo CBC:** Cifrar o mesmo bloco de pixels com a mesma chave, adicionando um **Vetor de Inicialização (IV)** de 128 bits.
   * Reconstruir cada arquivo gravando o `header` original seguido dos pixels cifrados em um novo arquivo binário (`wb`).

---

## 4. Resultado Esperado

* **`imagem_ecb.bmp`:** Como blocos idênticos de pixels geram blocos cifrados idênticos, o formato e os contornos da figura original continuarão visíveis no arquivo resultante.
* **`imagem_cbc.bmp`:** O encadeamento por XOR e o uso do Vetor de Inicialização (IV) distribuirão a difusão por toda a imagem, resultando em um ruído visual completamente estático e irreconhecível.