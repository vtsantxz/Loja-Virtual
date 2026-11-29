import tkinter as tk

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
}]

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

produtos = tk.Frame(area_principal, bg="#F1F5F9")
produtos.pack(side="right" , fill="both", expand=True)

titulo_produtos = tk.Label(produtos, text="Nossos produtos:", font=("Arial", 22 , "bold"))
titulo_produtos.pack(pady=20)

labels_estoque = {}

for produto in lista_produtos:

    card = tk.Frame(produtos, bg="lightblue", padx="15", pady="10")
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

    quantidade.pack(anchor="w")
    labels_estoque[produto["nome"]] = quantidade


inicio = tk.Button(menu, text="Início")
inicio.pack(fill="x", padx="10", pady="5")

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
         "produtos": carrinho.copy(), "total": total
    }

    historico_vendas.append(venda)
    print("Compra finalizada! Valor a pagar: R$ ", historico_vendas)

    carrinho.clear()
    visualizar_carrinho()


tela_carrinho = tk.Frame(area_principal, bg="#F1F5F9")

titulo_carrinho = tk.Label(tela_carrinho, text="Meu carrinho", font=("Arial", 22, "bold"), bg="#F1F5F9")
titulo_carrinho.pack(pady=20)

area_itens_carrinho = tk.Frame(tela_carrinho, bg="#F1F5F9")
area_itens_carrinho.pack(fill="both", expand=True, padx=20)


def mostrar_carrinho():
     produtos.pack_forget()
     tela_carrinho.pack(fill="both", expand=True)

def mostrar_produtos():
     tela_carrinho.pack_forget()
     produtos.pack(fill="both", expand=True)


botao_produtos = tk.Button(menu, text="Produtos", command=mostrar_produtos)
botao_produtos.pack(fill="x", padx="10", pady="5")

botao_carrinho = tk.Button(menu, text="Carrinho", command=mostrar_carrinho)
botao_carrinho.pack(fill="x", padx="10", pady="5")


janela.mainloop()

