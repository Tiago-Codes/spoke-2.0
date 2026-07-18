def select(select):
    for item, quantidade in select.items():
        # Se for dinheiro, mostra como moeda, senão mostra quantidade
        if item == 'euros':
            print(f" - Saldo: {quantidade:.2f}€")
        else:
            print(f" - {item.capitalize()}: {quantidade}")
