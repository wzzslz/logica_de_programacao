print("="*40)
print(f"{'SMARTWEB':^40}")
print("="*40)

valor = float(input("Digite O Valor "))

for nota in [2,5,10,20,50,100,200]:
    quantidade = valor // nota
    resto = valor % nota
    
    print("="*20)
    print(f"Nota:{nota}")
    print(f"Quantidade:\n{quantidade}")
    print(f"Resto:{resto}")





     
