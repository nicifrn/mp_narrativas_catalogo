import csv
import json
import sys

def converter_linha(linha):
    """Recebe um dicionário com os textos do CSV e devolve o dicionário convertido."""
    narrativa = dict(linha)
    narrativa["id"] = int(linha["id"])
    narrativa["ano_fonte"] = int(linha["ano_fonte"]) if linha["ano_fonte"] else None
    narrativa["url_fonte"] = linha["url_fonte"] if linha["url_fonte"] else None
    partes = linha["palavras_chave"].split(";")
    narrativa["palavras_chave"] = [p.strip() for p in partes if p.strip()]
    return narrativa

def ler_csv(caminho):
    narrativas = []
    with open(caminho, encoding="utf-8") as arquivo:
        for numero, linha in enumerate(csv.DictReader(arquivo), start=2):
            limpa = {coluna: valor.strip() for coluna, valor in linha.items()}
            try:
                narrativas.append(converter_linha(limpa))
            except ValueError:
                print(f"Linha {numero}: id ou ano_fonte não é número inteiro.")
                print("Rode antes o validador: python scripts\\validar.py ARQUIVO.csv")
                sys.exit(1)
    return narrativas


def gravar_json(narrativas, caminho):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(narrativas, arquivo, ensure_ascii=False, indent=2)


if len(sys.argv) != 3:
    print("Uso: python scripts\\converter.py ENTRADA.csv SAIDA.json")
    sys.exit(1)

caminho_csv = sys.argv[1]
caminho_json = sys.argv[2]

narrativas = ler_csv(caminho_csv)
gravar_json(narrativas, caminho_json)

print(f"{len(narrativas)} narrativas convertidas.")
print(f"JSON gravado em: {caminho_json}")