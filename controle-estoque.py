print('---------------------------------------------------SISTEMA DE VENDAS----------------------------------------------------------------')

i = 0;
total = 0;

venda = float (input("Digite o valor da venda ou -1 para sair"));

while venda != -1:

    i += 1;
    total += venda;

    venda = float (input("Digite o valor da venda ou -1 para sair"));

if i > 0:
    media = total / i;
else:
    media = 0;
    



print("-----------------------------------RELATORIO DO SISTEMA DE VENDAS----------------------------------------------------")
print(f"\n\Quantidade de vendas: {i}")
print(f"\nTotal vendido: R$ {total:.2f}")
print(f"\nMédia das medias: R$ {media:.2f}")
print("----------------------------------------------------------------------------------------------------------------------------------")
 
