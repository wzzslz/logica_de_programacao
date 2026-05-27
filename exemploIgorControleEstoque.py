
categorias = ("Alimento", "Bebidas", "Limpezas", "Higiene")
# tuplas



opc = -1
estoque = []

while opc != 0:
    print("""
[1] cadastrar
[2] remover
[3] mostrar
[0] saír
""")
    
    opc - 1
    valid =  True
    while valid:
        try:
            opc = int(input("qual é a opção "))
            if opc <0 or  opc > 3:
                valid = True
                print (" digite um valor valido ")
                continue
            valid =  False
        except:
            print( " valor valido erro ")

    if opc == 1:
        nome = str(input("Qual o nome do produto?: "))
        valor =  float(input("Qual o valor desse produto?: "))
        qnt = int(input("Quantidade dos produtos?: "))

        produto = {
    "nome":nome,
    "valor":valor,
    "quantidade":qnt,
    "categorias" : ""
    }
        
        contador = 0;
        for ctg in categorias:
            contador += 1
            print(f"[{contador}] {ctg}")

        opcC = int(input("Qual Categoria Você Quer Colocar Este Produto"))
        produto ["categorias"] = categorias[opcC - 1]
        print(estoque)
        estoque.append(produto)
        print(f'\nProduto {nome} Cadastrado!')

    elif opc == 2:
        remover = (input("Digite O Nome Do Produto Que Voce Quer Remover"))

        for item in estoque:
            if item["nome"] == remover:
                estoque.remove(item)
                print("Item Removido")
                
    
    elif opc == 3:
        if not estoque:
            print("\nO Estoque Está Vazio!")
        print("\nESTOQUE\n")

        for item in estoque:
            print(f"""
                  Produto: {item["nome"]}
                  Quantidade: {item['quantidade']}
                  Valor: {item['valor']}
                  Categorias: {item['categorias']}
                  """)
    elif opc == 0:
        print("Encerrando Programa!")
        break

    else: 
        print("Opção Inválida")

                

        







        





