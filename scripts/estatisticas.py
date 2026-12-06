
import csv
import sys
import os
from collections import Counter
import matplotlib.pyplot as plt


def calcular_estatisticas(caminho):
    total = 0
    tipos = Counter()
    mesorregioes = Counter()

    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)

        for linha in leitor:
            total += 1
            tipos[linha["tipo"]] += 1
            mesorregioes[linha["mesorregiao"]] += 1

    return total, tipos, mesorregioes


def gerar_grafico(contagem, titulo, eixo_x, nome, cor):
    categorias = list(contagem.keys())
    quantidades = list(contagem.values())

    plt.figure(figsize=(8, 5))

    barras = plt.bar(categorias, quantidades, color=cor)

    plt.title(titulo)
    plt.xlabel(eixo_x)
    plt.ylabel("Quantidade de narrativas")
    plt.bar_label(barras, padding=3)
    plt.ylim(0, max(quantidades, default=0) + 2)
    plt.tight_layout()

    caminho = os.path.join("resultados", nome)

    plt.savefig(caminho, dpi=150)
    plt.close()

    print(f"Gráfico salvo em: {caminho}")


if len(sys.argv) != 2:
    print("Uso: python scripts/estatisticas.py <arquivo.csv>")
    sys.exit(1)

caminho = sys.argv[1]
total, tipos, mesorregioes = calcular_estatisticas(caminho)

print(f"Total de narrativas: {total}")

print("\nNarrativas por tipo:")
for tipo, quantidade in tipos.items():
    percentual = quantidade / total * 100
    print(f"{tipo}: {quantidade} ({percentual:.1f}%)")

print("\nNarrativas por mesorregião:")
for mesorregiao, quantidade in mesorregioes.items():
    percentual = quantidade / total * 100
    print(f"{mesorregiao}: {quantidade} ({percentual:.1f}%)")

os.makedirs("resultados", exist_ok=True)

gerar_grafico(
    tipos,
    "Narrativas por tipo",
    "Tipo de narrativa",
    "narrativas_por_tipo.png",
    "steelblue"
)

gerar_grafico(
    mesorregioes,
    "Narrativas por mesorregião",
    "Mesorregião",
    "narrativas_por_mesorregiao.png",
    "seagreen"
)
