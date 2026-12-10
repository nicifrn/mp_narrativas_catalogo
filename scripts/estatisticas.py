
import csv
import sys
import os
from collections import Counter
import matplotlib.pyplot as plt


def calcular_estatisticas(caminho):
    total = 0
    municipios = set()
    tipos = Counter()
    publicos = Counter()
    mesorregioes = Counter()
    licencas = Counter()

    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)

        for linha in leitor:
            total += 1
            municipios.add(linha["municipio"].strip())
            tipos[linha["tipo"].strip()] += 1
            publicos[linha["publico"].strip()] += 1
            mesorregioes[linha["mesorregiao"].strip()] += 1
            licencas[linha["licenca"].strip()] += 1

    return total, municipios, tipos, publicos, mesorregioes, licencas


def gerar_grafico(contagem, eixo_x, nome, cor):
    categorias = list(contagem.keys())
    quantidades = list(contagem.values())

    plt.figure(figsize=(8, 5))

    barras = plt.bar(categorias, quantidades, color=cor)

    plt.xlabel(eixo_x)
    plt.ylabel("Quantidade de narrativas")
    plt.bar_label(barras, padding=3)
    plt.ylim(0, max(quantidades, default=0) + 2)
    plt.tight_layout()

    caminho = os.path.join("resultados", nome)

    plt.savefig(caminho, dpi=150, bbox_inches="tight")
    plt.close()

    print(f"Gráfico salvo em: {caminho}")


def adicionar_contagem(linhas, titulo, contagem, total):
    linhas.append("")
    linhas.append(titulo)

    for categoria, quantidade in contagem.items():
        percentual = quantidade / total * 100 if total > 0 else 0

        linhas.append(
            f"{categoria}: {quantidade} ({percentual:.1f}%)"
        )


def gerar_relatorio(total, municipios, tipos, publicos,
                    mesorregioes, licencas):

    linhas = [
        "ESTATÍSTICAS DO CATÁLOGO DE NARRATIVAS DO RN",
        "",
        f"Total de narrativas: {total}",
        f"Total de municípios diferentes: {len(municipios)}"
    ]

    adicionar_contagem(
        linhas, "Narrativas por tipo:", tipos, total
    )

    adicionar_contagem(
        linhas, "Narrativas por público:", publicos, total
    )

    adicionar_contagem(
        linhas, "Narrativas por mesorregião:", mesorregioes, total
    )

    adicionar_contagem(
        linhas, "Narrativas por licença:", licencas, total
    )

    conteudo = "\n".join(linhas)

    print(conteudo)

    caminho = os.path.join("resultados", "estatisticas.txt")

    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(conteudo + "\n")

    print(f"\nRelatório salvo em: {caminho}")


if len(sys.argv) != 2:
    print("Uso: python scripts/estatisticas.py <arquivo.csv>")
    sys.exit(1)

caminho = sys.argv[1]

total, municipios, tipos, publicos, mesorregioes, licencas = (
    calcular_estatisticas(caminho)
)

os.makedirs("resultados", exist_ok=True)

gerar_relatorio(
    total, municipios, tipos, publicos,
    mesorregioes, licencas
)

gerar_grafico(
    tipos,
    "Tipo de narrativa",
    "grafico_tipo.png",
    "steelblue"
)

gerar_grafico(
    mesorregioes,
    "Mesorregião",
    "grafico_mesorregiao.png",
    "seagreen"
)
