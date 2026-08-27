from PIL import Image
from tkinter import filedialog

def converter_mensagem_para_binario(mensagem):
    lista_binaria = []
    for letra in mensagem:
        lista_binaria.append(format(ord(letra), '08b'))
    return lista_binaria

def converter_inteiro_binario(valor_cor):
    return format(valor_cor, '08b')

def converter_binario_inteiro(binario_string):
    return int(binario_string, 2)

def trocar_lsb(binario_cor, lsb):
    lista_binario = list(binario_cor)
    lista_binario[-1] = lsb
    return ''.join(lista_binario)

def trocar_pixel_lsb(mensagem_binaria, lista_pixel, bit_continuar):
    indice_mensagem_binaria = 0
    for indice_pixel in range(len(lista_pixel)):
        novas_cores = []
        for valor_cor in lista_pixel[indice_pixel]:
            binario_cor = converter_inteiro_binario(valor_cor)
            if indice_mensagem_binaria == 8:
                novas_cores.append(converter_binario_inteiro(trocar_lsb(binario_cor, bit_continuar)))
            else:
                novas_cores.append(converter_binario_inteiro(
                    trocar_lsb(binario_cor, mensagem_binaria[indice_mensagem_binaria])
                ))
            indice_mensagem_binaria += 1
        lista_pixel[indice_pixel] = tuple(novas_cores)
    return lista_pixel

def esteganografia_lsb(pixels, lista_binaria):

    GROUP_SIZE = 3
    indice_pixel_global = 0

    for indice in range(len(lista_binaria)):
        pixel_atual = []
        for i in range(GROUP_SIZE):
            pixel_atual.append(pixels[indice_pixel_global + i])

        eh_ultima_letra = (indice == len(lista_binaria) - 1)
        bit_continuar = '0' if eh_ultima_letra else '1'

        novo_pixel = trocar_pixel_lsb(
            mensagem_binaria=lista_binaria[indice],
            lista_pixel=pixel_atual,
            bit_continuar=bit_continuar
        )

        indice_pixel_global += GROUP_SIZE
        yield novo_pixel

def criptografar(mensagem):
    lista_binaria = converter_mensagem_para_binario(mensagem)

    caminho_imagem = filedialog.askopenfilename(
        title="Selecione o arquivo PNG",
        filetypes=[
            ("PNG files", "*.png"),
            ("All files", "*.*")
        ]
    )

    if not caminho_imagem:
        print("Nenhum arquivo foi selecionado.")
        exit()

    imagem = Image.open(caminho_imagem)
    if imagem.mode != 'RGB':
        imagem = imagem.convert('RGB')

    comprimento, largura = imagem.size

    if len(lista_binaria) * 3 > comprimento * largura:
        print("Mensagem grande demais para essa imagem.")
        exit()

    nova_imagem = imagem.copy()
    pixels = list(nova_imagem.get_flattened_data())

    pixel_index = 0
    for lista_pixel in esteganografia_lsb(pixels=pixels, lista_binaria=lista_binaria):
        for pixel in lista_pixel:
            y, x = divmod(pixel_index, comprimento)
            nova_imagem.putpixel((x, y), pixel)
            pixel_index += 1

    caminho_saida = filedialog.asksaveasfilename(
        title="Salvar o novo arquivo PNG",
        defaultextension=".png",
        filetypes=[
            ("PNG files", "*.png"),
            ("All files", "*.*")
        ],
        initialfile="imagem_criptografada.png"
    )

    if not caminho_saida:
        print("Salvamento cancelado.")
        exit()

    nova_imagem.save(caminho_saida)
    print(f"Imagem salva em: {caminho_saida}")
    return lista_binaria

def descriptografar(caminho_imagem):
    imagem = Image.open(caminho_imagem)
    pixels = list(imagem.get_flattened_data())
    GROUP_SIZE = 3
    mensagem = ''
    for indice in range(0, len(pixels), GROUP_SIZE):
        caractere, continuar_flag = descriptografar_caractere(pixels[indice : indice + 3])
        mensagem += caractere
        if continuar_flag == '0':
            break

    print(f"Mensagem descriptografada: {mensagem}")

def descriptografar_caractere(lista_pixels):
    binario_string = ''
    continuar_flag = ''
    indice = 0
    for pixel in lista_pixels:
        for cor in pixel:
            lista_cor = list(converter_inteiro_binario(cor))
            if indice != 8:
                binario_string += lista_cor[-1]
                indice += 1
            else:
                continuar_flag = lista_cor[-1]
    caractere = chr(int(binario_string, 2))

    return caractere, continuar_flag

def main():
    print("Criptografador de PNG em Python")
    escolha = int(input(
        "[1] Criptografar\n"
        "[2] Descriptografar\n"
        "Escolha: "
    ))

    if escolha == 1:
        mensagem = input("Escreva sua mensagem: ")
        lista_binaria = criptografar(mensagem)

    elif escolha == 2:

        caminho_imagem = filedialog.askopenfilename(
        title="Selecione o arquivo PNG",
        filetypes=[
            ("PNG files", "*.png"),
            ("All files", "*.*")
            ]
        )

        if not caminho_imagem:
            print("Nenhum arquivo foi selecionado.")
            exit()

        descriptografar(caminho_imagem)

    else:
        print("Opção inválida.")


if __name__ == "__main__":
    main()