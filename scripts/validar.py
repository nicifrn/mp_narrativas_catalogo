
import csv
import sys
import os


COLUNAS = [
    "id", "titulo", "tipo", "publico", "municipio",
    "mesorregiao", "texto", "palavras_chave", "fonte",
    "url_fonte", "ano_fonte", "licenca"
]

OBRIGATORIAS = [
    "id", "titulo", "tipo", "publico", "municipio",
    "mesorregiao", "texto", "fonte", "licenca"
]

LISTAS = {
    "tipo": ["lenda", "conto", "causo", "mito", "cordel"],
    "publico": ["infantil", "juvenil", "adulto", "livre"],
    "mesorregiao": ["oeste", "central", "agreste", "leste"],
    "licenca": [
        "dominio_publico", "cc_by", "cc_by_sa",
        "direitos_reservados", "desconhecida"
    ]
}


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


def conferir_listas(numero, linha, erros):
    for coluna, permitidos in LISTAS.items():
        valor = linha[coluna].strip()

        if valor == "":
            continue

        if valor not in permitidos:
            erros.append((numero, coluna, "fora_da_lista"))


def conferir_repetido(numero, linha, ids_vistos, erros):
    valor = linha["id"].strip()

    if valor == "":
        return

    try:
        identificador = int(valor)
    except ValueError:
        return

    if identificador in ids_vistos:
        erros.append((numero, "id", "repetido"))
    else:
        ids_vistos.add(identificador)


def validar(caminho):
    total = 0
    erros = []
    ids_vistos = set()

    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)

        if leitor.fieldnames != COLUNAS:
            print("Erro: cabeçalho inválido.")
            sys.exit(1)

        for numero, linha in enumerate(leitor, start=2):
            total += 1
            conferir_vazios(numero, linha, erros)
            conferir_inteiros(numero, linha, erros)
            conferir_listas(numero, linha, erros)
            conferir_repetido(numero, linha, ids_vistos, erros)

    return total, erros


def gravar_relatorio(erros, caminho):
    nome = os.path.splitext(os.path.basename(caminho))[0]
    saida = os.path.join("resultados", f"erros_{nome}.csv")

    os.makedirs("resultados", exist_ok=True)

    with open(saida, "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["linha", "coluna", "erro"])

        for erro in erros:
            escritor.writerow(erro)

    return saida


if len(sys.argv) != 2:
    print("Uso: python scripts/validar.py <arquivo.csv>")
    sys.exit(1)

caminho = sys.argv[1]
total, erros = validar(caminho)

for numero, coluna, erro in erros:
    print(f"Linha {numero}, coluna {coluna}: {erro}")

print(f"Narrativas lidas: {total}")
print(f"Erros encontrados: {len(erros)}")

relatorio = gravar_relatorio(erros, caminho)
print(f"Relatório salvo em: {relatorio}")
