import PyPDF2
from tkinter import Tk, filedialog

def criptografar():

    root = Tk()
    root.withdraw()

    caminho_pdf = filedialog.askopenfilename(
        title="Selecione o arquivo PDF",
        filetypes=[
            ("PDF files", "*.pdf"),
            ("All files", "*.*")
        ]
    )

    if not caminho_pdf:
        print("Nenhum arquivo foi selecionado.")
        exit()

    with open(caminho_pdf, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        writer = PyPDF2.PdfWriter()

        writer.append_pages_from_reader(reader)

        mensagem = input("Digite aqui sua mensagem secreta: ")

        metadata = reader.metadata
        metadata.update({"/key": mensagem})
        writer.add_metadata(metadata)

    caminho_saida = filedialog.asksaveasfilename(
        title="Salvar o novo arquivo PDF",
        defaultextension=".pdf",
        filetypes=[
            ("PDF files", "*.pdf"),
            ("All files", "*.*")
        ],
        initialfile="hidden.pdf"
    )

    if not caminho_saida:
        print("Salvamento cancelado.")
        exit()

    with open(caminho_saida, "wb") as output_file:
        writer.write(output_file)

    print("Mensagem escondida com sucesso!")
    print(f"Arquivo salvo em: {caminho_saida}")

def descriptografar():

    caminho_pdf = filedialog.askopenfilename(
        title="Selecione o arquivo PDF",
        filetypes=[
            ("PDF files", "*.pdf"),
            ("All files", "*.*")
        ]
    )

    with open(caminho_pdf, 'rb') as file:
        reader= PyPDF2.PdfReader(file)

        metadata= reader.metadata
        for key in metadata:
            print(f"{key} : {metadata[key]}")

def main():
        
    print("Criptografador de PDF em Python")

    escolha = int(input("[1] Criptografar\n"
                    "[2] Descriptografar\n"
                    "Escolha: "))

    if escolha == 1:

        criptografar()

    elif escolha == 2:

        descriptografar()

    else:
        print("Opção inválida.")

if __name__ == "__main__":
    main()