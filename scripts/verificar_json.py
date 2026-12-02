import csv
import json
import sys


def valor_esperado(coluna, texto):
    if coluna == "id":
        return int(texto)
    if coluna == "ano_fonte":
        return int(texto) if texto else None
    if coluna == "url_fonte":
        return texto if texto else None
    if coluna == "palavras_chave":
        return [p.strip() for p in texto.split(";") if p.strip()]
    return texto


def verificar(caminho_csv, caminho_json):
    with open(caminho_csv, encoding="utf-8") as arquivo:
        linhas = list(csv.DictReader(arquivo))
    with open(caminho_json, encoding="utf-8") as arquivo:
        narrativas = json.load(arquivo)

    if len(linhas) != len(narrativas):
        return len(linhas), len(narrativas), None

    diferencas = []
    for numero, (linha, narrativa) in enumerate(zip(linhas, narrativas), start=2):
        colunas = list(linha.keys())
        if set(narrativa.keys()) != set(colunas):
            diferencas.append(f"Linha {numero}: chaves diferentes das 12 colunas")
            continue
        for coluna in colunas:
            esperado = valor_esperado(coluna, linha[coluna].strip())
            encontrado = narrativa[coluna]
            if esperado != encontrado:
                diferencas.append(
                    f"Linha {numero}, coluna {coluna}: "
                    f"esperado {json.dumps(esperado, ensure_ascii=False)}, "
                    f"encontrado {json.dumps(encontrado, ensure_ascii=False)}"
                )
    return len(linhas), len(narrativas), diferencas


if len(sys.argv) != 3:
    print("Uso: python scripts\\verificar_json.py ARQUIVO.csv ARQUIVO.json")
    sys.exit(1)

total_csv, total_json, diferencas = verificar(sys.argv[1], sys.argv[2])

print(f"Narrativas no CSV: {total_csv}")
print(f"Narrativas no JSON: {total_json}")

if diferencas is None:
    print("A quantidade de narrativas é diferente. Conferência interrompida.")
    sys.exit(1)

for diferenca in diferencas:
    print(diferenca)
print(f"Diferenças: {len(diferencas)}")