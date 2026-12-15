vendas = "1500"
despesas = "450.75"

vendas = int(vendas)
despesas = float(despesas)

saldo = vendas - despesas

percentual_despesas = (despesas / vendas) *100

print(f"Saldo: {saldo}")
print(f"Percentual de despesas: {percentual_despesas:.2f}%\n")

print(type(vendas))
print(type(despesas))