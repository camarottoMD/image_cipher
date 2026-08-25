from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from PIL import Image
import os
from pathlib import Path

key = os.urandom(16)
iv = os.urandom(16)

def image_standardization(PATH_FOLDER, image_arch):
    path_full = os.path.join(PATH_FOLDER, image_arch)

    img = Image.open(path_full)

    img = img.convert("L").point(lambda x: 0 if x < 128 else 255, '1')

    img.save(f"{PATH_FOLDER}/img.bmp")
    

    with open(f"{PATH_FOLDER}/img.bmp", "rb") as img_to_bit:
        bits = img_to_bit.read()
        header = bits[:54]
        payload = bits[54:]
    return payload, header

def encryptation(key, payload, header, iv, PATH_FOLDER):
    payload_padded = pad(payload, AES.block_size) #adicionando pad
    cipher_ecb = AES.new(key, AES.MODE_ECB)
    payload_ecb = cipher_ecb.encrypt(payload_padded)

    #criação do modo cbc e encriptação da mensagem padronizada como multiplo de 128 bits
    chipher_cbc = AES.new(key, AES.MODE_CBC, iv=iv)
    payload_cbc = chipher_cbc.encrypt(payload_padded)

    #reconstrução da imagem
    with open(os.path.join(PATH_FOLDER, "img_cifrada_ecb.bmp"), "wb") as img_ecb:
        img_ecb.write(header + payload_ecb[:len(payload)])

    with open(os.path.join(PATH_FOLDER, "img_cifrada_cbc.bmp"), "wb") as img_cbc:
        img_cbc.write(header + payload_cbc[:len(payload)])

path_folder = "img/"
payload, header = image_standardization(PATH_FOLDER=path_folder, image_arch="image.png") 
encryptation(key, payload, header, iv, path_folder)