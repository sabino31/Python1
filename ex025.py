import tkinter as tk  # Importa a biblioteca de interface gráfica (GUI) e a apelida de 'tk' para facilitar o uso.
from tkinter import messagebox  # Importa especificamente o módulo de caixas de mensagem para exibir alertas e resultados.

def div_numeros():  # Define a função chamada 'div_numeros' que será executada quando o botão for clicado.
    try:  # Inicia um bloco de 'tentativa' para monitorar erros (exceções) que possam ocorrer no código abaixo.
        num1 = float(entry_num1.get())  # Pega o texto do primeiro campo, converte para número decimal (float) e guarda na variável num1.
        num2 = float(entry_num2.get())  # Pega o texto do segundo campo, converte para número decimal (float) e guarda na variável num2.
        resultado = num1 / num2  # Realiza a divisão matemática entre num1 e num2 e armazena o valor em 'resultado'.
        messagebox.showinfo("Resultado", f"O quociente é : {resultado}")  # Abre uma janela popup informativa mostrando o resultado do cálculo.
    except ValueError:  # Se ocorrer um erro de valor (ex: usuário digitou letras em vez de números), executa este bloco.
        messagebox.showerror("Erro", "Por favor, insira números válidos.")  # Mostra uma janela de erro pedindo para inserir apenas números.
    except ZeroDivisionError:  # Se o usuário tentar dividir por zero (o que é matematicamente impossível), executa este bloco.
        messagebox.showerror("Erro", " Divisão por zero não é permitida.")  # Mostra uma janela de erro avisando sobre a divisão por zero.

# Criando a janela principal
janela = tk.Tk()  # Cria a instância da janela principal da aplicação.
janela.title("Calculadora de Divisão")  # Define o texto que aparecerá na barra de título da janela.

# Criando os widgets (elementos visuais)
label_num1 = tk.Label(janela, text="Dividendo:")  # Cria um rótulo de texto (Label) com a palavra "Dividendo:".
label_num1.grid(row=0, column=0, padx=10, pady=5, sticky="e")  # Posiciona o rótulo na linha 0, coluna 0, alinhado à direita ('e' de East).

entry_num1 = tk.Entry(janela)  # Cria um campo de entrada de texto onde o usuário digitará o primeiro número.
entry_num1.grid(row=0, column=1, padx=10, pady=5)  # Posiciona o campo de entrada na linha 0, coluna 1, ao lado do rótulo.

label_num2 = tk.Label(janela, text="Divisor:")  # Cria um segundo rótulo de texto com a palavra "Divisor:".
label_num2.grid(row=1, column=0, padx=10, pady=5, sticky="e")  # Posiciona este rótulo na linha 1, coluna 0, também alinhado à direita.

entry_num2 = tk.Entry(janela)  # Cria um segundo campo de entrada de texto para o divisor.
entry_num2.grid(row=1, column=1, padx=10, pady=5)  # Posiciona o campo de entrada na linha 1, coluna 1.

botao_div = tk.Button(janela, text="Dividir", command=div_numeros)  # Cria um botão com o texto "Dividir" e liga ele à função 'div_numeros'.
botao_div.grid(row=2, columnspan=2, padx=100, pady=50)  # Posiciona o botão na linha 2, ocupando 2 colunas para ficar centralizado.

# Rodando o loop principal
janela.mainloop()  # Inicia o ciclo de vida da janela, mantendo-a aberta e aguardando interações do usuário.
