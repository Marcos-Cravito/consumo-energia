# ⚡ Calculadora de Consumo Elétrico

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Projeto-black?logo=github)
![Energia](https://img.shields.io/badge/Energia-Consumo%20El%C3%A9trico-yellow)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen)

## 📌 Sobre o projeto

A **Calculadora de Consumo Elétrico** é um programa desenvolvido em Python para estimar o consumo mensal de energia elétrica de um aparelho.

O usuário informa o nome do aparelho, sua potência em watts e o tempo médio de uso diário. O programa calcula o consumo aproximado em **kWh por mês** e também apresenta uma estimativa de custo.

## 🐍 Linguagem utilizada

O projeto foi desenvolvido utilizando:

- Python 3

## 🧮 Fórmula utilizada

O consumo mensal é calculado pela fórmula:

```text
consumoMensal = (potencia * horasDia * 30) / 1000
```

Onde:

- `potencia` = potência do aparelho em watts (W)
- `horasDia` = quantidade média de horas utilizadas por dia
- `30` = quantidade aproximada de dias no mês
- `1000` = conversão de watts para quilowatts

## 💰 Custo estimado

Além do consumo mensal, o programa calcula uma estimativa de custo utilizando o valor fixo de:

```text
R$ 0,75 por kWh
```

O cálculo utilizado é:

```text
custoEstimado = consumoMensal * 0.75
```

## ▶️ Como executar

1. Certifique-se de ter o Python instalado.
2. Abra o terminal na pasta do projeto.
3. Execute o comando:

```bash
python app.py
```

4. Informe os dados solicitados pelo programa.

## 💻 Exemplo de uso

```text
Digite o nome do aparelho: Geladeira
Digite a potência do aparelho em watts (W): 100
Digite o tempo médio de uso diário em horas: 15

--- Consumo de Energia ---
Aparelho: Geladeira
Consumo estimado: 45.00 kWh/mês
Custo estimado: R$ 33.75 por mês
```

## 📁 Estrutura do projeto

```text
projetos/
└── consumo-energia/
    ├── app.py
    └── README.md
```

## 🚀 Objetivo

Este projeto foi criado para praticar:

- Algoritmos de programação
- Programação estruturada
- Entrada e saída de dados
- Operações matemáticas
- Estrutura de decisão `if`
- Desenvolvimento em Python
- Organização e publicação de projetos com Git e GitHub
