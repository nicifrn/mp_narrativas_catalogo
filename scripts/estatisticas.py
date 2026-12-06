
import csv
import sys
from collections import Counter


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


if len(sys.argv) != 2:
    print("Uso: python scripts/estatisticas.py <arquivo.csv>")
    sys.exit(1)

caminho = sys.argv[1]
total, tipos, mesorregioes = calcular_estatisticas(caminho)

print(f"Total de narrativas: {total}")

print("\nNarrativas por tipo:")
for tipo, quantidade in tipos.items():
    print(f"{tipo}: {quantidade}")

print("\nNarrativas por mesorregião:")
for mesorregiao, quantidade in mesorregioes.items():
    print(f"{mesorregiao}: {quantidade}")
