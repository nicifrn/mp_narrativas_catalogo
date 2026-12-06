
import csv
import sys


COLUNAS = [
    "id", "titulo", "tipo", "publico", "municipio",
    "mesorregiao", "texto", "palavras_chave", "fonte",
    "url_fonte", "ano_fonte", "licenca"
]

OBRIGATORIAS = [
    "id", "titulo", "tipo", "publico", "municipio",
    "mesorregiao", "texto", "fonte", "licenca"
]


def conferir_vazios(numero, linha, erros):
    for coluna in OBRIGATORIAS:
        if linha[coluna].strip() == "":
            erros.append((numero, coluna, "vazio"))


def conferir_inteiros(numero, linha, erros):
    for coluna in ["id", "ano_fonte"]:
        valor = linha[coluna].strip()

        if valor == "":
            continue

        try:
            inteiro = int(valor)
        except ValueError:
            erros.append((numero, coluna, "nao_inteiro"))
            continue

        if coluna == "ano_fonte":
            if inteiro < 1500 or inteiro > 2026:
                erros.append((numero, coluna, "fora_da_faixa"))


def validar(caminho):
    total = 0
    erros = []

    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)

        if leitor.fieldnames != COLUNAS:
            print("Erro: cabeçalho inválido.")
            sys.exit(1)

        for numero, linha in enumerate(leitor, start=2):
            total += 1
            conferir_vazios(numero, linha, erros)
            conferir_inteiros(numero, linha, erros)

    return total, erros


if len(sys.argv) != 2:
    print("Uso: python scripts/validar.py <arquivo.csv>")
    sys.exit(1)

caminho = sys.argv[1]
total, erros = validar(caminho)

for numero, coluna, erro in erros:
    print(f"Linha {numero}, coluna {coluna}: {erro}")

print(f"Narrativas lidas: {total}")
print(f"Erros encontrados: {len(erros)}")
