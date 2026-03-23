# app.py - Calculadora de Consumo Elétrico Inteligente

print("="*30)
print("  CALCULADORA DE ENERGIA  ")
print("="*30)

aparelho = input("Digite o nome do aparelho: ")
potencia = float(input(f"Digite a potência do(a) {aparelho} em Watts (W): "))
horas_dia = float(input(f"Horas de uso diário do(a) {aparelho}: "))

consumo_mensal = (potencia * horas_dia * 30) / 1000
custo_estimado = consumo_mensal * 0.75 

print("\n" + "-"*30)
print(f"🔹 Aparelho: {aparelho}")
print(f"🔹 Consumo mensal: {consumo_mensal:.2f} kWh/mês")
print(f"💰 Custo estimado: R$ {custo_estimado:.2f} (Base R$ 0,75/kWh)")
print("-" * 30)
---
# ⚡ Calculadora de Consumo Elétrico Inteligente

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)

## 🎯 Objetivo
Sistema simples em Python para estimar o consumo mensal de energia e o custo aproximado na conta de luz.

## 📐 Fórmula
$$consumoMensal = \frac{potencia(W) \times horasDia \times 30}{1000}$$

## 🛠️ Tecnologias
- Python 3
- GitHub Web Editor
