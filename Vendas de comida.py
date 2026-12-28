vendas = []

while True:
    produto = input("Produto (ou digite 'sair' para fechar): ")
    if produto.lower() == "sair":
        break
    
    qtd = int(input("Quantidade: "))
    preco = float(input("Preço unitário: "))
    total = qtd * preco
    
    vendas.append({"produto": produto, "qtd": qtd, "total": total})
    print(f"✅ Adicionado: {produto} - R$ {total:.2f}\n")

# Mostra o fechamento final
soma_geral = sum(item["total"] for item in vendas)
print("=== RESUMO DO DIA ===")
for v in vendas:
    print(f"{v['qtd']}x {v['produto']} = R$ {v['total']:.2f}")
print(f"💰 TOTAL GERAL: R$ {soma_geral:.2f}")
with open("fechamento_loja.csv", "w", encoding="utf-8") as arquivo:
    arquivo.write("Produto;Quantidade;Total\n")
    for v in vendas:
        arquivo.write(f"{v['produto']};{v['qtd']};{v['total']:.2f}\n")
    arquivo.write(f"TOTAL GERAL;;{soma_geral:.2f}\n")

print("📄 Planilha gerada com sucesso!")





