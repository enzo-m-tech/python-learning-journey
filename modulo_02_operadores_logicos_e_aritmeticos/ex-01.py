orcamento = 3500.00
custo_fotografia = 450.00
custo_video = 800.00
custo_anuncios = 1200.00

custo_total = custo_fotografia + custo_video + custo_anuncios
print(f"O custo total da campanha foi de {custo_total:.2f}\n")

quanto_sobrou = orcamento - custo_total
print(f"Sobrou {quanto_sobrou:.2f} do orçamento inicial\n")

percentual_gasto = (custo_total / orcamento) *100
print(f"{percentual_gasto:.2f} foi o percentual gasto por serviço\n")

quinze_porcento_do_orcamento = (orcamento * 15) / 100
print(f"{quinze_porcento_do_orcamento} Esse valor se refere a 15% do orçamento inicial\n")

media_dos_servicos  =  custo_total/3
print(f"{media_dos_servicos:.2f} Esse valor se refere a média dos três serviços")





