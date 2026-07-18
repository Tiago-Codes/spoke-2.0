import main
def passarDia():
    print("pasou de dia")
    main.oscilarprecos()
    MainMenu()


def ComprarMaterias():
    print(f"""
    1;ferro{main.vendasg["ferro"]}
    2;prata{main.vendasg["prata"]}
    3;ouro{main.vendasg["ouro"]}
""")
    opeçao = input("degite a opeção: ")
    quantidade = input("degite uma quantidade")
    if opeçao == 1:
        main.comprar("ferro",quantidade)




    
def MainMenu():
    print("""
    1;passar turno
    2;comprar materias
    3;vender materias
    4;sair        
""")
    opeçao=input("degite a opeção: ")
    if opeçao == 1:
        passarDia()
    elif opeçao == 2: