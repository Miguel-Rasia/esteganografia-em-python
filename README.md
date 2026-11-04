# Esteganografia em Python

## Conceito do projeto
Este projeto visa aplicar esteganografia, isto é, a arte de esconder algo dentro de alguma coisa, em arquivos PDF e PNG, utilizando a linguagem Python para isso.

Ambos os programas contam com funções para criptografar e descriptografar os arquivos.

## Pré-requisitos e recursos utilizados
### Pré-requisito
- Python3
- Editor de código (IDE) ou terminal

### Recursos utilizados
- Python3
- biblioteca Pillow (PIL)
- biblioteca Tkinter
- biblioteca PyPDF2

Além disso, foi utilizado o curso "Complete Steganography Course With Python" do Abdul Wahab, disponível no Youtube.  
https://www.youtube.com/watch?v=Ngrtqq9AmaE&t=8475s  


## Passo a passo

1. Baixei o conteúdo do curso [aqui](https://github.com/Shawnyt159/beginner_steganography_course_udemy)  
2. Estudei o conteúdo do curso  
3. Escrevi o código traduzido e com recursos mais amigáveis para todos os usuários.

## Instalação

1. Clone ou baixe manualmente os arquivos deste [repositório](https://github.com/Miguel-Rasia/esteganografia-em-python)
2. Se não possuir Python3, instale na sua máquina neste [link](https://www.python.org/downloads/release/python-3147/).
3. Se não possuir quaisquer das bibliotecas mencionadas em "Pré-requisitos e recursos utilizados", abra o terminal e digite "pip install (nome da biblioteca)"

## Execução
1. Abra os arquivos .py em uma IDE e executa o programa ou utilize-os em um terminal

## Desenvolvimento

### Programa PDF
O programa foi dividido em três funções:

- `main()`: exibe o menu e, de acordo com a opção escolhida pelo usuário, chama a função de criptografar ou de descriptografar.
- `criptografar()`: abre uma janela do Tkinter para selecionar o PDF (a janela principal é ocultada com `withdraw()` para aparecer apenas a seleção de arquivo). Em seguida, o PyPDF2 lê o arquivo e copia todas as suas páginas para um novo PDF. A mensagem digitada pelo usuário é adicionada aos metadados do novo arquivo com a chave `/key`, e por fim o Tkinter abre outra janela para escolher onde salvar o resultado (nome padrão `hidden.pdf`).
- `descriptografar()`: abre o PDF selecionado pelo usuário, lê seus metadados e exibe todos os pares chave/valor, entre eles a mensagem escondida em `/key`.

A mensagem não altera o conteúdo visível do PDF, somente os metadados do arquivo, por isso o documento continua sendo aberto normalmente.

### Programa PNG
O programa utiliza a técnica de LSB (Least Significant Bit), que consiste em alterar o bit menos significativo de cada valor de cor (R, G e B) de um pixel. Como essa mudança altera a cor em no máximo 1 unidade de 255, ela é imperceptível ao olho humano.

Cada caractere da mensagem ocupa 3 pixels (9 valores de cor): 8 valores guardam os bits do caractere e o nono guarda um bit de continuação, que vale `1` se ainda há mais caracteres e `0` se aquele é o último.

O programa foi dividido nas seguintes partes:

- **Funções de conversão** (`converter_mensagem_para_binario()`, `converter_inteiro_binario()` e `converter_binario_inteiro()`): transformam a mensagem em uma lista de binários de 8 bits (um por caractere) e convertem valores de cor entre inteiro e binário.
- `trocar_lsb()` e `trocar_pixel_lsb()`: substituem o último bit de cada valor de cor pelo bit da mensagem e, no nono valor, pelo bit de continuação.
- `esteganografia_lsb()`: percorre a mensagem de 3 em 3 pixels, define o bit de continuação de cada caractere e entrega os pixels modificados.
- `criptografar()`: abre a imagem pelo Tkinter e a converte para RGB com o Pillow. Verifica se a mensagem cabe na imagem, grava os pixels alterados em uma cópia dela e abre uma janela para escolher onde salvar o novo PNG (nome padrão `imagem_criptografada.png`).
- `descriptografar()` e `descriptografar_caractere()`: leem os pixels da imagem de 3 em 3, extraem o LSB dos 8 primeiros valores de cor para remontar o caractere e usam o nono valor para saber se devem continuar ou parar.
- `main()`: exibe o menu e chama a função escolhida pelo usuário.

## Problemas conhecidos
Para o programa PDF, não há nenhuma criptografia que escondade forma segura a sua mensagem, apenas uma alteração nos metadados que podem ser facilmente visualizadas por ferramentas específicas.  
Já o programa PNG não é capaz de armazenar uma mensagem muito grande dependendo do tamanho da imagem. A quantidade máxima de caracteres é obtida pela fórmula ((comprimento da imagem * largura da imagem) / 3) - 4. Além disso se a imagem for salva ou alterada para o formato .JPEG, ela sofrerá compressões que perdem permanentemente parte do conteúdo, consequentemente há o risco de se perder parte da mensagem também. Se a mensagem possuir caracteres não presentes na tabela ASCII, eles não serão exibidos.

## Autor
Miguel Rasia ([Miguel-Rasia](https://github.com/Miguel-Rasia))

## Imagens

![Comparação](imagens/comparacao.png)
![Criptografia](imagens/criptografar.png)
![Descriptografia](imagens/descriptografar.png)
