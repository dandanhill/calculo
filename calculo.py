tempo_servico = int(input("Digite o tempo de serviço em anos: "))
fgts = float(input("Informe o valor do FGTS: "))

if tempo_servico > 1: 
    multa = fgts * 0.4
    print(f"A multa será de R$ {multa:.2f}.")
else:
    print("Não há multa recisória, pois o tempo de serviço é menor ou igual a 1 ano.")