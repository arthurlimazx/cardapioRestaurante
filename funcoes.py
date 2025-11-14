from tabulate import tabulate

def carregar_cardapio(listaCardapioGeral):
    cardapiogeral=[
            {"id":1,"item":"Pizza de calabresa","preço":32},
            {"id":2,"item":"Pizza de frango","preço":32},
            {"id":3,"item":"Pizza portuguesa","preço":35}
        ]
    

    listaCardapioGeral.append(cardapiogeral)
def exibir_cardapio(listaCardapioGeral):
    for m in listaCardapioGeral:
        print(tabulate(m, headers="keys"))
def adicionar_pedido(listaCardapio, listaCardapioGeral):
    iditem=int(input("Me diga o id do seu item: "))
    quant=int(input("Desses itens, quantos você quer?"))
    
    
    pedido={
        "ID":iditem,
        "quantidade":quant


    }