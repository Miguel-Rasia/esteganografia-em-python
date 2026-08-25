print("Criptografador de PDF em Python")

choice = int(input("[1] Criptografar\n"
                   "[2] Descriptografar\n"))

if choice == 1:

    import PyPDF2
    from tkinter import Tk, filedialog

    root = Tk()
    root.withdraw()

    pdf_path = filedialog.askopenfilename(
        title="Selecione o arquivo PDF",
        filetypes=[
            ("PDF files", "*.pdf"),
            ("All files", "*.*")
        ]
    )

    if not pdf_path:
        print("Nenhum arquivo foi selecionado.")
        exit()

    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        writer = PyPDF2.PdfWriter()

        writer.append_pages_from_reader(reader)

        message = input("Digite aqui sua mensagem secreta: ")

        metadata = reader.metadata
        metadata.update({"/key": message})
        writer.add_metadata(metadata)

    output_path = filedialog.asksaveasfilename(
        title="Salvar o novo arquivo PDF",
        defaultextension=".pdf",
        filetypes=[
            ("PDF files", "*.pdf"),
            ("All files", "*.*")
        ],
        initialfile="hidden.pdf"
    )

    if not output_path:
        print("Salvamento cancelado.")
        exit()

    with open(output_path, "wb") as output_file:
        writer.write(output_file)

    print("Mensagem escondida com sucesso!")
    print(f"Arquivo salvo em: {output_path}")

elif choice == 2:

    import PyPDF2
    from tkinter import Tk, filedialog

    pdf_path = filedialog.askopenfilename(
        title="Selecione o arquivo PDF",
        filetypes=[
            ("PDF files", "*.pdf"),
            ("All files", "*.*")
        ]
    )

    with open(pdf_path, 'rb') as file:
        reader= PyPDF2.PdfReader(file)

        metadata= reader.metadata
        for key in metadata:
            print(f"{key} : {metadata[key]}")

else:
    print("Opção inválida.")