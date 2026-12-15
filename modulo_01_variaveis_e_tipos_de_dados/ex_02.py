quantidade = "35"
preco = "19.90"

quantidade = int(quantidade)
preco = float(preco)

print(type(quantidade))
print(type(preco))

print(f"\nQuantidade: {quantidade}")
print(f"Preço: R$ {preco:.2f}")