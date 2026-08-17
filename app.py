import customtkinter
from tkinter import filedialog
from nucleo_conversao_simples import converter_imagens_para_pdf 

cor_de_fundo = "#1C1C1C"
cor_do_texto = "#F2F2F7"
cor_degrade = "#363636"

fonte_titulo = ("Segoe UI", 22, "bold")
fonte_texto = ("Segoe UI", 13)
fonte_botao = ("Segoe UI", 14)

fotos_escolhidas = []
caminho_para_salvar = None  # onde o PDF final vai ser salvo



#config da janela
def mostrar_alerta(titulo, mensagem):
    alerta = customtkinter.CTkToplevel(janela)
    alerta.title("")
    alerta.geometry("280x180")
    alerta.resizable(False, False)
    alerta.configure(fg_color=cor_de_fundo)

    alerta.transient(janela)
    alerta.grab_set()

    label_titulo = customtkinter.CTkLabel(
        alerta, text=titulo, font=("Segoe UI", 15, "bold"),
        text_color=cor_do_texto
    )
    label_titulo.pack(pady=(24, 8), padx=20)

    label_mensagem = customtkinter.CTkLabel(
        alerta, text=mensagem, font=fonte_texto,
        text_color=cor_do_texto, wraplength=220, justify="center"
    )
    label_mensagem.pack(pady=(0, 16), padx=20)

    botao_ok = customtkinter.CTkButton(
        alerta, text="OK", font=fonte_botao,
        fg_color="transparent", hover_color=cor_degrade,
        text_color=cor_degrade, corner_radius=0,
        border_width=0, command=alerta.destroy
    )
    botao_ok.pack(side="bottom", fill="x", ipady=8)



#funnções
def selecionar_fotos():
    caminhos = filedialog.askopenfilenames(
        title="Escolha as fotos",
        filetypes=[("Imagens", "*.jpg *.jpeg *.png *.gif")]
    )

    if caminhos:
        for caminho in caminhos:
            fotos_escolhidas.append(caminho)

    atualizar_lista_na_tela()

def atualizar_lista_na_tela():
    caixa_de_lista.configure(state="normal")
    caixa_de_lista.delete("1.0", "end")
    for caminho in fotos_escolhidas:
        nome_do_arquivo = caminho.split("/")[-1].split("\\")[-1]
        caixa_de_lista.insert("end", nome_do_arquivo + "\n")
    caixa_de_lista.configure(state="disabled")

def escolher_onde_salvar():
    global caminho_para_salvar

    caminho_escolhido = filedialog.asksaveasfilename(
        title="Salvar PDF como",
        defaultextension=".pdf",
        filetypes=[("Arquivo PDF", "*.pdf")]
    )

    if caminho_escolhido:
        caminho_para_salvar = caminho_escolhido
        nome_do_arquivo = caminho_escolhido.split("/")[-1].split("\\")[-1]
        label_local_salvar.configure(text=nome_do_arquivo, text_color=cor_do_texto)

def converter():
    if len(fotos_escolhidas) == 0:
        mostrar_alerta("Nenhuma foto selecionada", "Escolha pelo menos uma foto antes de converter.")
        return

    if not caminho_para_salvar:
        mostrar_alerta("Escolha onde salvar", "Toque em \"Onde salvar\" para escolher o destino do PDF.")
        return

    try:
        converter_imagens_para_pdf(fotos_escolhidas, caminho_para_salvar)
        mostrar_alerta("Pronto!", "Seu PDF foi criado com sucesso.")
    except Exception as erro:
        mostrar_alerta("Algo deu errado", str(erro))



#interface
customtkinter.set_appearance_mode("light")
customtkinter.set_default_color_theme("blue")

janela = customtkinter.CTk()
janela.title("Imagem para PDF")
janela.geometry("360x520")
janela.configure(fg_color=cor_de_fundo)

titulo = customtkinter.CTkLabel(
    janela, text="Imagem → PDF", font=fonte_titulo, text_color=cor_do_texto
)
titulo.pack(pady=(36, 4))

subtitulo = customtkinter.CTkLabel(
    janela, text="Selecione fotos e junte tudo em um PDF",
    font=fonte_texto, text_color=cor_do_texto
)
subtitulo.pack(pady=(0, 24))

botao_selecionar = customtkinter.CTkButton(
    janela, text="Selecionar fotos", font=fonte_botao,
    fg_color=cor_degrade, hover_color="#20B2AA",
    corner_radius=12, height=44
)
botao_selecionar.configure(command=selecionar_fotos)
botao_selecionar.pack(pady=6, padx=32, fill="x")

caixa_de_lista = customtkinter.CTkTextbox(
    janela, width=296, height=160, corner_radius=12,
    fg_color=cor_degrade, text_color=cor_do_texto,
    font=fonte_texto, border_width=0
)
caixa_de_lista.pack(pady=16, padx=32)
caixa_de_lista.configure(state="disabled")

botao_salvar_como = customtkinter.CTkButton(
    janela, text="Onde salvar", font=fonte_botao,
    fg_color=cor_degrade, hover_color="#20B2AA",
    text_color=cor_do_texto, corner_radius=12, height=44
)
botao_salvar_como.configure(command=escolher_onde_salvar)
botao_salvar_como.pack(pady=6, padx=32, fill="x")

label_local_salvar = customtkinter.CTkLabel(
    janela, text="Nenhum local escolhido ainda", font=("Segoe UI", 11),
    text_color=cor_do_texto
)
label_local_salvar.pack(pady=(4, 20))

botao_converter = customtkinter.CTkButton(
    janela, text="Converter para PDF", font=fonte_botao,
    fg_color=cor_degrade, hover_color="#20B2AA",
    corner_radius=12, height=44
)
botao_converter.configure(command=converter)
botao_converter.pack(pady=6, padx=32, fill="x")

janela.mainloop()