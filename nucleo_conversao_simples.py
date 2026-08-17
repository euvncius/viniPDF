from PIL import Image


def converter_imagens_para_pdf(lista_de_fotos, nome_do_pdf):
    fotos_prontas = [] #guarda as fotos que estao prontas

    
    for caminho_da_foto in lista_de_fotos: #for - repete para cada foto que tem na lista
        foto = Image.open(caminho_da_foto)
        foto.seek(0) # se for um gif ele vai pegar o primeiro quadro '0'

        if foto.mode != "RGB": #so aceita fotos em RGB e se nao tiver vamos converter 
            foto = foto.convert("RGB") #aqui rola a conversao 

        fotos_prontas.append(foto) #aqui ele joga a foto que esta pronta dentro da lista criada para elas 

    primeira_foto = fotos_prontas[0] #a primeira foto pronta vira a base
    outras_fotos = fotos_prontas[1:] #aqui ajustamos a posição para que uma nao fique entrando na frente da outra, cria uma linha continua 

    primeira_foto.save(
        nome_do_pdf,
        save_all=True,
        append_images=outras_fotos,
        resolution=150.0,  # controla o tamanho da pagina no pdf
    ) #salva tudo junto como um pdf

    print("PDF criado com sucesso:", nome_do_pdf) #autoexplicativo xd


if __name__ == "__main__":
    minhas_fotos = [r"C:\Users\thais\OneDrive\Pictures\1130403575232856485.jpeg",r"C:\Users\thais\OneDrive\Pictures\download.jpeg"]
    converter_imagens_para_pdf(minhas_fotos, r"C:\Users\thais\OneDrive\Pictures\pdfs\resultadoimagens.pdf")