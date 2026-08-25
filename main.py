from Crypto.Cipher import AES
from PIL import Image
import os

img = Image.open("img/img.jpg")
#converte para tonalidades de cinza e aplica o threshold
"""
    No lambda ele passa por cada pixel verificando sua cor, caso seja menor
    que 128 ele altera o pixel para branco, caso seja maior, altera para 
    preto. O '1' fala que ele deve ser um imagem binaria, onde cada pixel
    precisa ser 0 ou 1. Isso tem que ser assim por conta da similaridade de
    cada bit para poder mostrar o padrão visualmente.
"""
img_bmp = img.convert("L").point(lambda x: 0 if x < 128 else 255, '1')

img_bmp.save("img/img.bmp")
print(img_bmp.format, img_bmp.size, img_bmp.mode)

#abrir a imagem em leitura binaria
with open("img/img.bmp", "rb") as img_to_bit:
    bits = img_to_bit.read()
    header = bits[:54]
    content = bits[54:]
