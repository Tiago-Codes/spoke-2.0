import mostrar
import time
import random
#variaveis------------------------
inicial= {
    "euros":100,
    "variacao":10,
    }
vendasg = {
    'ferro': 0.1,
    'prata': 10.0,
    'ouro': 100.0,}
inventario = {
    'euros': 0.0,
    'ferro': 0,
    'prata': 0,
    'ouro': 0,}
#variaveis------------------------
def inicio():
    inventario.euros = inicial.euros
def oscilarprecos():
    maximo = 1 + 100 / (inicial['variacao'])
    minimo = 1 - 100 / (inicial['variacao'])
    for item, preco_atual in vendasg.items():
        fator = random.uniform(minimo, maximo)
        
        # Calcula o novo preço e atualiza o dicionário
        novo_preco = preco_atual * fator
        vendasg[item] = round(novo_preco, 2) # Arredonda para 2 casas decimais
mostrar.select(inventario)
while True :
    oscilarprecos()
    mostrar.select(vendasg)
    time.sleep(1)