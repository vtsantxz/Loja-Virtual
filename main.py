import tkinter as tk
from tkinter import messagebox

lista_produtos = [{
    "nome" : "Notebook" ,
    "preco": 3500.00 , 
    "quantidade" : 10

},
{
    "nome" : "Mouse" , 
    "preco" : 80.00 ,
    "quantidade" : 25

},
{
    "nome" : "Teclado" ,
    "preco" : 150.00 ,
    "quantidade" : 21

},
{ "nome" : "Fone de Ouvido" ,
  "preco" : 35.00 ,
   "quantidade" : 14
   
}]

#janela principal
janela = tk.Tk()

janela.title("LOJA VIRTUAL")
janela.geometry("900x600")
janela.resizable(False, False)

cabecalho = tk.Frame(janela, bg="#1E293B", height=80)
cabecalho.pack(fill="x")

titulo = tk.Label(cabecalho, text="LOJA VIRTUAL", font=("Arial", 22 , "bold"), bg="#1E293B", fg="white")
titulo.pack(pady="20")

conteudo = tk.Frame(janela)
conteudo.pack(fill="both", expand=True)

area_principal = tk.Frame(conteudo)
area_principal.pack(side="right", fill="both", expand=True)

menu = tk.Frame(conteudo, bg="#334155", width="200")
menu.pack(side="left", fill="y")
menu.pack_propagate(False)

tela_inicio = tk.Frame(area_principal, bg="#F1F5F9")
titulo_inicio = tk.Label(tela_inicio, text="Painel da loja",
    font=("Arial", 22, "bold"),
    bg="#F1F5F9")

titulo_inicio.pack(pady=20) 

#tela produtos
produtos = tk.Frame(area_principal, bg="#F1F5F9")
produtos.pack(side="right" , fill="both", expand=True)

titulo_produtos = tk.Label(produtos, text="Nossos produtos:", font=("Arial", 22 , "bold"))
titulo_produtos.pack(pady=20)

#tela de compras feitas
tela_vendas = tk.Frame(area_principal, bg="#F1F5F9" )
titulo_vendas = tk.Label(tela_vendas, text="Suas Compras", font=("Arial", 22 , "bold"), bg="#F1F5F9")
titulo_vendas.pack(pady=20)

#tela adicionar produtos
tela_adicionar = tk.Frame(area_principal, bg="#F1F5F9")
area_formulario = tk.Frame(tela_adicionar, bg= "#F1F5F9")
area_formulario.pack(expand=True)

titulo_adicionar = tk.Label(
    area_formulario,
    text="Adicionar novo produto:",
    font=("Arial", 20, "bold"),
    bg="#F1F5F9"
)
titulo_adicionar.pack(pady=20)

area_indicadores = tk.Frame(tela_inicio, bg="#F1F5F9")
area_indicadores.pack(fill="x", padx=20, pady=20)

# Produtos cadastrados
card_produtos = tk.Frame(
    area_indicadores,
    bg="#DBEAFE",
    padx=20,
    pady=20
)
card_produtos.pack(side="left", expand=True, fill="x", padx=10)

tk.Label(
    card_produtos,
    text="Produtos cadastrados",
    bg="#DBEAFE",
    font=("Arial", 12)
).pack()

valor_produtos = tk.Label(
    card_produtos,
    text="0",
    bg="#DBEAFE",
    font=("Arial", 22, "bold")
)
valor_produtos.pack()


# Itens em estoque
card_estoque = tk.Frame(
    area_indicadores,
    bg="#DCFCE7",
    padx=20,
    pady=20
)
card_estoque.pack(side="left", expand=True, fill="x", padx=10)

tk.Label(
    card_estoque,
    text="Itens em estoque",
    bg="#DCFCE7",
    font=("Arial", 12)
).pack()

valor_estoque = tk.Label(
    card_estoque,
    text="0",
    bg="#DCFCE7",
    font=("Arial", 22, "bold")
)
valor_estoque.pack()
card_vendas = tk.Frame(
    area_indicadores,
    bg="#F3E8FF",
    padx=20,
    pady=20
)
card_vendas.pack(side="left", expand=True, fill="x", padx=10)

tk.Label(
    card_vendas,
    text="Vendas realizadas",
    bg="#F3E8FF",
    font=("Arial", 12)
).pack()

valor_vendas = tk.Label(
    card_vendas,
    text="0",
    bg="#F3E8FF",
    font=("Arial", 22, "bold")
)
valor_vendas.pack()


# Faturamento
card_faturamento = tk.Frame(
    area_indicadores,
    bg="#FEF3C7",
    padx=20,
    pady=20
)
card_faturamento.pack(side="left", expand=True, fill="x", padx=10)

tk.Label(
    card_faturamento,
    text="Faturamento",
    bg="#FEF3C7",
    font=("Arial", 12)
).pack()

valor_faturamento = tk.Label(
    card_faturamento,
    text="R$ 0,00",
    bg="#FEF3C7",
    font=("Arial", 22, "bold")
)
valor_faturamento.pack()

#atualizar a tela inicial
def atualizar_painel():

    quantidade_produtos = len(lista_produtos)

    quantidade_estoque = sum(
        produto["quantidade"] for produto in lista_produtos
    )

    valor_produtos.config(text=str(quantidade_produtos))

    valor_estoque.config(text=str(quantidade_estoque))
    quantidade_vendas = len(historico_vendas)

    faturamento = sum(
        venda["total"] for venda in historico_vendas
    )

    valor_vendas.config(text=str(quantidade_vendas))

    valor_faturamento.config(
        text=f"R$ {faturamento:.2f}"
    )

tk.Label(
    area_formulario,
    text="Nome do produto:",
    bg="#F1F5F9",
    font=("Arial", 12)
).pack(pady=5)

entrada_nome = tk.Entry(area_formulario, font=("Arial", 12))
entrada_nome.pack(pady=5)

# Preço
tk.Label(
    area_formulario,
    text="Preço:",
    bg="#F1F5F9",
    font=("Arial", 12)
).pack(pady=5)

entrada_preco = tk.Entry(area_formulario, font=("Arial", 12))
entrada_preco.pack(pady=5)

# Quantidade
tk.Label(
    area_formulario,
    text="Quantidade em estoque:",
    bg="#F1F5F9",
    font=("Arial", 12)
).pack(pady=5)

entrada_quantidade = tk.Entry(area_formulario, font=("Arial", 12))
entrada_quantidade.pack(pady=5)

def cadastrar_produto():

    nome = entrada_nome.get().strip()
    preco = entrada_preco.get().replace(",", ".")
    quantidade = entrada_quantidade.get()

    # Verificar campos vazios
    if not nome or not preco or not quantidade:
        messagebox.showwarning("Atenção", "Preencha todos os campos!")
        return

    # Verificar se o produto já existe
    for produto in lista_produtos:
        if produto["nome"].lower() == nome.lower():
            messagebox.showwarning("Atenção", "Esse produto já existe!")
            return

    # Converter os valores
    try:
        preco = float(preco)
        quantidade = int(quantidade)

        if preco <= 0 or quantidade < 0:
            messagebox.showwarning(
                "Atenção",
                "Informe um preço positivo e uma quantidade não negativa."
            )
            return

    except ValueError:
        messagebox.showerror(
            "Erro",
            "Preço ou quantidade inválidos!"
        )
        return

    # Criar o produto
    novo_produto = {
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade
    }

    lista_produtos.append(novo_produto)

    # Atualizar a loja
    mostrar_lista_produtos()

    # Limpar os campos
    entrada_nome.delete(0, tk.END)
    entrada_preco.delete(0, tk.END)
    entrada_quantidade.delete(0, tk.END)

    messagebox.showinfo("Sucesso", "Produto cadastrado!")

botao_cadastrar = tk.Button(
    area_formulario,
    text="Cadastrar produto",
    command=cadastrar_produto,
    bg="#16A34A",
    fg="white",
    font=("Arial", 12, "bold")
)

botao_cadastrar.pack(pady=15)


#tela carrinho
tela_carrinho = tk.Frame(area_principal, bg="#F1F5F9")
titulo_carrinho = tk.Label(tela_carrinho, text="Meu carrinho", font=("Arial", 22, "bold"), bg="#F1F5F9")
titulo_carrinho.pack(pady=20)


#barra lateral produtos
container_produtos = tk.Frame(produtos, bg="#F1F5F9")
container_produtos.pack(fill="both", expand=True, padx=20)

canvas_produtos = tk.Canvas(container_produtos,
                    bg="#F1F5F9", highlightthickness=0)
barra_produtos = tk.Scrollbar(container_produtos, orient="vertical", command=canvas_produtos.yview)

area_produtos = tk.Frame(canvas_produtos, bg="#F1F5F9")

area_produtos.bind(
    "<Configure>",
    lambda evento: canvas_produtos.configure(
        scrollregion=canvas_produtos.bbox("all")
    )
)

janela_canvas_produtos = canvas_produtos.create_window(
    (0, 0),
    window=area_produtos,
    anchor="nw"
)

canvas_produtos.configure(yscrollcommand=barra_produtos.set)

canvas_produtos.bind(
    "<Configure>",
    lambda evento: canvas_produtos.itemconfigure(
        janela_canvas_produtos,
        width=evento.width
    )
)

canvas_produtos.pack(side="left", fill="both", expand=True)
barra_produtos.pack(side="right", fill="y")


labels_estoque = {}

def mostrar_lista_produtos():

    for widget in area_produtos.winfo_children():
         widget.destroy()

    labels_estoque.clear()

    for produto in lista_produtos:

        card = tk.Frame(area_produtos, bg="lightblue", padx="15", pady="10")
        card.pack(fill="x" , padx="20", pady="8")

        nome = tk.Label(card, text=produto["nome"], font=("Arial", 14 , "bold"), bg="lightblue")
        nome.pack(anchor="w")
    
        preco = tk.Label(card, text=f"Preço: R$ {produto["preco"]:.2f}", font=("Arial", 11), bg="lightblue")
        preco.pack(anchor="w")
    
        quantidade = tk.Label(card, text=f"Disponível: {produto["quantidade"]} unidades.", font=("Arial", 10), bg="lightblue" )
        quantidade.pack(anchor="w")

        botao_adicionar = tk.Button(
        card,
        text="Adicionar ao carrinho",
        command=lambda p=produto: adicionar_carrinho(p), bg="#4169E1")
        botao_adicionar.pack(pady=5 , anchor="w",)

        labels_estoque[produto["nome"]] = quantidade

mostrar_lista_produtos()

carrinho = []
historico_vendas = []


def visualizar_carrinho():

        for widget in area_itens_carrinho.winfo_children():
             widget.destroy()
        for item in carrinho:
            subtotal = item["preco"] * item["quantidade"]
            produto = tk.Label(area_itens_carrinho,
                                text= f'{item["nome"]} : R$ {item["preco"]:.2f} / Quantidade: {item["quantidade"]} / Subtotal: R$ {subtotal:.2f}',
                               font=("Arial", 12), bg="white")
            print(item["nome"], "-" ,item["preco"] )
            produto.pack(fill="x", pady=5)

            botao_remove = tk.Button(area_itens_carrinho, text="Remova uma unidade", 
                                     command=lambda p=item: remover_carrinho(p), bg="#DC2626", fg="white")
            botao_remove.pack(anchor="w", pady=5)

def remover_carrinho(item):

    # Procurar o produto original no estoque
    for produto in lista_produtos:

        if produto["nome"] == item["nome"]:

            produto["quantidade"] += 1

            labels_estoque[produto["nome"]].config(
                text=f"Disponível: {produto['quantidade']} unidades."
            )

            break

    # Remover uma unidade do carrinho
    item["quantidade"] -= 1

    # Se não houver mais unidades, remover o produto
    if item["quantidade"] == 0:
        carrinho.remove(item)

    visualizar_carrinho()


def adicionar_carrinho(produto):

    if produto["quantidade"] <= 0 :
         print("Produto sem estoque!")
         return

    for item in carrinho:
             
        if item["nome"] == produto["nome"]:
            item["quantidade"] += 1
            produto["quantidade"] -= 1
            labels_estoque[produto["nome"]].config(
    text=f"Disponível: {produto['quantidade']} unidades.")
            visualizar_carrinho()
            return 

    novo_item = {
        "nome": produto["nome"],
        "preco": produto["preco"],
        "quantidade": 1
    }
    carrinho.append(novo_item)
    produto["quantidade"] -= 1
    labels_estoque[produto["nome"]].config(
    text=f"Disponível: {produto['quantidade']} unidades.")

    visualizar_carrinho()

def finalizar_compra():

    if not carrinho:
         print("O carrinho está vazio.")
         return
    total = 0 

    for item in carrinho:
         subtotal = item["preco"] * item["quantidade"]
         total += subtotal

    venda = {
    "produtos": [item.copy() for item in carrinho],
    "total": total
}
    historico_vendas.append(venda)
    print("Compra finalizada! Valor a pagar: R$ ", historico_vendas)

    carrinho.clear()
    visualizar_carrinho()


def visualizar_historico():
    for widget in area_historico.winfo_children():
          widget.destroy()
          return
    
    for indice, venda in enumerate(historico_vendas, start=1):

         card = tk.Frame(area_historico, bg="white", padx="15", pady=10)
         card.pack(fill="x", pady=8)

         titulo = tk.Label(card, text=f"Compra #{indice}", font=("Arial", 14 , 'bold'),bg="white")
         titulo.pack(anchor="w")

         for item in venda["produtos"]:
              produto = tk.Label(card, text=f'{item["nome"]} - Quantidade: {item["quantidade"]}', bg="white"
                                 , font=("Arial", 11))
              produto.pack(anchor="w")

         total = tk.Label(card, text=f'Total: R$ {venda["total"]:.2f}', font=("Arial", 12 , "bold"), bg="white")
         total.pack(anchor="w", pady=5)
    return



area_historico = tk.Frame(tela_vendas,  bg="#F1F5F9")
area_historico.pack(fill="both", padx=20 , pady=20 )

container_carrinho = tk.Frame(tela_carrinho, bg="#F1F5F9")
container_carrinho.pack(fill="both", expand=True, padx=20)

canvas = tk.Canvas(container_carrinho,
                    bg="#F1F5F9", highlightthickness=0)
barra_rolagem = tk.Scrollbar(container_carrinho, orient="vertical", command=canvas.yview)

area_itens_carrinho = tk.Frame(canvas, bg="#F1F5F9")

area_itens_carrinho.bind(
    "<Configure>",
    lambda evento: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

janela_canvas = canvas.create_window(
    (0, 0),
    window=area_itens_carrinho,
    anchor="nw"
)

canvas.configure(yscrollcommand=barra_rolagem.set)

canvas.bind(
    "<Configure>",
    lambda evento: canvas.itemconfigure(
        janela_canvas,
        width=evento.width
    )
)

canvas.pack(side="left", fill="both", expand=True)
barra_rolagem.pack(side="right", fill="y")

botao_finalizar = tk.Button(
    tela_carrinho,
    text="Finalizar compra",
    command=finalizar_compra,
    bg="#16A34A",
    fg="white",
    font=("Arial", 12, "bold")
)

botao_finalizar.pack(pady=10)

def esconder_telas():
    produtos.pack_forget()
    tela_carrinho.pack_forget()
    tela_vendas.pack_forget()
    tela_adicionar.pack_forget()
    tela_inicio.pack_forget()

def mostrar_inicio():
    esconder_telas()
    atualizar_painel()
    tela_inicio.pack(fill="both", expand=True)

def mostrar_produtos():
    esconder_telas()
    produtos.pack(fill="both", expand=True)


def mostrar_carrinho():
    esconder_telas()
    tela_carrinho.pack(fill="both", expand=True)


def mostrar_historico():
    esconder_telas()
    visualizar_historico()
    tela_vendas.pack(fill="both", expand=True)


def mostrar_adicinar():
     esconder_telas()
     tela_adicionar.pack(fill="both", expand=True)

inicio = tk.Button(
    menu,
    text="Início",
    command=mostrar_inicio
)
inicio.pack(fill="x", padx=10, pady=5)

botao_produtos = tk.Button(menu, text="Produtos", command=mostrar_produtos)
botao_produtos.pack(fill="x", padx="10", pady="5")

botao_carrinho = tk.Button(menu, text="Carrinho", command=mostrar_carrinho)
botao_carrinho.pack(fill="x", padx="10", pady="5")

botao_historico = tk.Button(
    menu,
    text="Compras",
    command=mostrar_historico
)
botao_historico.pack(fill="x", padx="10", pady="5")

botao_adicionar = tk.Button(
    menu,
    text="Adicionar produto",
    command=mostrar_adicinar
)
botao_adicionar.pack(fill="x", padx=10, pady=5)


janela.mainloop()

