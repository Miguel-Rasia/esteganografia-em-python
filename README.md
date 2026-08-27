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

## Problemas conhecidos
Para o programa PDF, não há nenhuma criptografia que escondade forma segura a sua mensagem, apenas uma alteração nos metadados que podem ser facilmente visualizadas por ferramentas específicas.  
Já o programa PNG não é capaz de armazenar uma mensagem muito grande dependendo do tamanho da imagem. A quantidade máxima de caracteres é obtida pela fórmula ((comprimento da imagem * largura da imagem) / 3) - 4. Além disso se a imagem for salva ou alterada para o formato .JPEG, ela sofrerá compressões que perdem permanentemente parte do conteúdo, consequentemente há o risco de se perder parte da mensagem também. Se a mensagem possuir caracteres não presentes na tabela ASCII, eles não serão exibidos.

## Autor
Miguel Rasia ([Miguel-Rasia](https://github.com/Miguel-Rasia))

## Imagens

![Comparação](imagens/comparacao.png)
![Criptografia](imagens/criptografar.png)
![Descriptografia](imagens/descriptografar.png)
