def calcular_percentual(valor_carro, em_oferta):
    if valor_carro >= 200000 and em_oferta == "nao":
        return 0.15, "OURO"  # Retorna dois valores
    elif valor_carro >= 100000 and em_oferta == "nao":
        return 0.10, "PRATA"
    else:
        return 0.00, "BRONZE"

faturamento_acumulado = 0
relatorio_veiculos = []
while True:
    nome_do_produto = input("Qual o modelo do carro?  ")
    relatorio_veiculos.append(nome_do_produto)
    valor = float(input("Qual o valor do veículo? "))
    quantidade = int(input("Quantas unidades foram vendidas? "))
    oferta = input("Está em oferta? (sim/nao)").lower().strip()

    percentual, faixa = calcular_percentual(valor, oferta)

    # 2. Cálculo do faturamento 
    valor_bruto_total = valor * quantidade
    valor_desconto_total = (valor * percentual) * quantidade # Desconto unitário x Qtd
    valor_liquido_total = valor_bruto_total - valor_desconto_total

    # 3. Output Profissional
    print("-" * 30)
    print(f"Produto: {nome_do_produto} (Faixa: {faixa})")
    print(f"Qtd Vendida: {quantidade}")
    print(f"Total Bruto: R$ {valor_bruto_total:.2f}")
    print(f"Total Desconto: R$ {valor_desconto_total:.2f}")
    print(f"Total Líquido: R$ {valor_liquido_total:.2f}")
    print("-" * 30)

    faturamento_acumulado += valor_liquido_total

    continuar = input("Deseja realizar uma nova venda? (s/n)")
    print("-" * 30)
    if continuar == "n":
        
        break

print(f"O faturamento total é: R$ {faturamento_acumulado: .2f}")
print(f"Produtos vendidos hoje: {relatorio_veiculos}")

print("--- RELATÓRIO FINAL ---")
for carro in relatorio_veiculos:
    print(f"-> {carro}")