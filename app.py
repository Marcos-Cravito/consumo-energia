# Pede o nome do aparelho
aparelho = input("Digite o nome do aparelho: ")

# Pede a potência em watts
potencia = float(input("Digite a potência do aparelho em watts (W): "))

# Pede as horas de uso por dia
horas_dia = float(input("Digite o tempo médio de uso diário em horas: "))

# Verifica se os valores são válidos
if potencia > 0 and horas_dia > 0:
    # Calcula o consumo mensal
    consumo_mensal = (potencia * horas_dia * 30) / 1000

    # Define o valor do kWh
    valor_kwh = 0.75

    # Calcula o custo estimado
    custo_estimado = consumo_mensal * valor_kwh

    # Mostra os resultados
    print("\n--- Consumo de Energia")
    print(f"Aparelho: {aparelho}")
    print(f"Consumo estimado: {consumo_mensal:.2f} kWh/mês")
    print(f"Custo estimado: R$ {custo_estimado:.2f} por mês")
else:
    # Mostra uma mensagem de erro
    print("A potência e o tempo de uso devem ser maiores que zero.")
