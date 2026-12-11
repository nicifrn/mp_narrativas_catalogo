# Catálogo estruturado de narrativas populares do RN

Conjunto de dados de narrativas populares do Rio Grande do Norte (lendas, contos, causos, mitos e cordéis) para o acervo do projeto **Narrativas** (NIC/IFRN). O resultado é uma planilha com narrativas reais, de fontes citáveis, conferida por um validador e convertida para JSON, com o formato documentado.

**Orientador:** Prof. Bruno Gomes (@brunogomesifrn) - NIC/IFRN

**Período:** 23/11/2026 a 10/12/2026, em 3 sprints

---

## A equipe e as tarefas

Três alunos trabalham em paralelo. O que liga o trabalho dos três é o **formato da planilha**: o Ítalo preenche e valida esse formato, o Samuel converte esse formato para JSON e o Gleidson gera dados fictícios nesse formato. O formato está fechado desde o início, então **ninguém espera por ninguém**.

| Quem | O que faz | Plano de trabalho |
|---|---|---|
| **Ítalo** (@italogomees) | Define o formato da planilha, preenche com narrativas reais do RN, programa o validador da planilha (`scripts/validar.py`) e as estatísticas, integra o trabalho dos colegas e escreve o RCC | [Plano de desenvolvimento](docs/01_italo_v2_narrativas_desenvolvimento.md) · [Plano de escrita do RCC](docs/01_italo_v2_narrativas_escrita.md) |
| **Samuel** (@samuelmarinho10) | Programa o conversor de CSV para JSON (`scripts/converter.py`) e o verificador, que confere se o JSON saiu igual ao CSV (`scripts/verificar_json.py`) | [Plano do Samuel](docs/01_italo_v2_aluno_1.md) |
| **Gleidson** (@gleidsonxsz) | Programa o gerador de narrativas fictícias (`scripts/gerar_fake.py`), com opção de inserir erros de propósito para testar o validador | [Plano do Gleidson](docs/01_italo_v2_aluno_2.md) |

**Cada um mexe só nos seus arquivos.** No final, integrar é **rodar** os programas em sequência, e não juntar código.

> **Comece por aqui:** leia o **seu** plano inteiro na segunda, 23/11, antes de começar. **Não há *issues*: o plano é o seu roteiro.** Ele tem o que programar, em que ordem, com quais comandos e onde pesquisar. Siga as sprints na ordem e marque as caixas da "Entrega da sprint" à medida que for terminando.

## Cronograma resumido

| Sprint | Período | Ítalo | Samuel | Gleidson |
|---|---|---|---|---|
| 1 | 23/11 a 26/11 | Formato documentado e estrutura do repositório (**PR até 24/11**); 10 primeiras narrativas | Arquivo de teste e primeira versão do conversor (**PR até 26/11**) | Gerador de narrativas corretas (**PR até 26/11**) |
| 2 | 27/11 a 03/12 | 20 narrativas, `validar.py` e `estatisticas.py` (**PR até 03/12**) | Conversor completo e verificador (**PR até 03/12**) | Erros de propósito e gabarito (**PR até 03/12**) |
| 3 | 04/12 a 10/12 | Integração (04/12), `resumo.md` e README final (**PR até 07/12**); Resultados, Conclusão, Resumo e Título | Ajustes pedidos depois da integração | Ajustes pedidos depois da integração |

Os detalhes e as datas de cada entrega estão nos planos.

## Documentos de apoio

- [Projeto Narrativas](docs/projeto_narrativas.md): resumo do projeto pai.
- [Orientações de escrita do TCC](docs/orientacoes_escrita_tcc.md): estrutura, citações, referências, figuras e tabelas (ABNT). Vale para o RCC do Ítalo.
- [Protótipos da plataforma](docs/prototipos/): telas do portal. A tela [`narrativa_detalhes.png`](docs/prototipos/narrativa_detalhes.png) mostra os campos de onde vem a maior parte das colunas da planilha.
- [Formato da planilha](docs/formato_planilha.md)

## Como trabalhar no repositório

- A *branch* padrão é a `develop`. Cada aluno cria a sua `feature/...` a partir dela e abre um *pull request* (PR) para a `develop` ao final de cada sprint.
- Ninguém faz *commit* direto na `main` nem na `develop`: tudo entra por PR, revisado pelo orientador.
- No PR, preencha o modelo (sprint, objetivo, o que foi feito, como testar) e avise no grupo da equipe.
- Dúvidas, travamentos e pedidos de ajuste vão para o grupo da equipe.

O passo a passo completo (comandos, mensagens de *commit*, o que fazer quando travar) está na seção "Como trabalhar no repositório" de cada plano.

## Estrutura do repositório

As pastas `dados/`, `scripts/` e `resultados/` são criadas pelo Ítalo na Sprint 1. Ao final, o repositório fica assim:

```
mp_narrativas_catalogo/
├── .github/pull_request_template.md
├── dados/          ← modelo.csv, narrativas.csv, narrativas.json e os arquivos de teste
├── scripts/        ← validar.py, estatisticas.py, converter.py, verificar_json.py, gerar_fake.py
├── resultados/     ← gráficos, estatísticas, relatórios de erros e resumo
├── docs/           ← planos de trabalho, formato da planilha e documentos de apoio
├── .gitignore
├── requirements.txt
└── README.md
```

## Como rodar

### 1. Requisitos

- Git;
- Python 3 (testado com a versão 3.15.2), disponível no PATH do sistema;
- Pip;
- Matplotlib (instalado pelo arquivo `requirements.txt`).

### 2. Instalação

Clone o repositório:

```powershell
git clone -b develop https://github.com/nicifrn/mp_narrativas_catalogo.git
cd mp_narrativas_catalogo
```

Crie e ative o ambiente virtual no Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

Todos os comandos seguintes devem ser executados na raiz do repositório.

### 3. Validação do catálogo real

Execute o validador:

```powershell
python scripts/validar.py dados/narrativas.csv
```

Resultado esperado:

- Narrativas lidas: 20;
- Erros encontrados: 0.

O relatório é salvo em `resultados/erros_narrativas.csv`.

O relatório da validação inicial está preservado em `resultados/erros_narrativas_antes.csv`.

### 4. Geração das estatísticas

```powershell
python scripts/estatisticas.py dados/narrativas.csv
```

Arquivos gerados:

- `resultados/estatisticas.txt`;
- `resultados/grafico_tipo.png`;
- `resultados/grafico_mesorregiao.png`.

### 5. Conversão do catálogo para JSON

```powershell
python scripts/converter.py dados/narrativas.csv dados/narrativas.json
```

O arquivo convertido é salvo em `dados/narrativas.json`.

### 6. Verificação do JSON

```powershell
python scripts/verificar_json.py dados/narrativas.csv dados/narrativas.json
```

Resultado esperado:

```text
Narrativas no CSV: 20
Narrativas no JSON: 20
Diferenças: 0
```

### 7. Teste do validador com erros intencionais

```powershell
python scripts/validar.py dados/teste_validador.csv
```

Resultado esperado: 8 narrativas lidas e 7 erros encontrados.

O relatório é salvo em `resultados/erros_teste_validador.csv`.

### 8. Teste com 100 narrativas fictícias

Gere a base fictícia:

```powershell
python scripts/gerar_fake.py 100
```

Execute o validador:

```powershell
python scripts/validar.py dados/fake/fake_100.csv
```

Compare o relatório com o gabarito:

```powershell
Compare-Object (Get-Content dados/fake/fake_100_gabarito.csv) (Get-Content resultados/erros_fake_100.csv)
```

Resultado esperado: 9 erros inseridos pelo gerador e 9 erros encontrados pelo validador.

O comando de comparação não deve apresentar nenhuma saída.

### 9. Teste com 1.000 narrativas fictícias

Gere a base fictícia:

```powershell
python scripts/gerar_fake.py 1000
```

Execute o validador:

```powershell
python scripts/validar.py dados/fake/fake_1000.csv
```

Compare o relatório com o gabarito:

```powershell
Compare-Object (Get-Content dados/fake/fake_1000_gabarito.csv) (Get-Content resultados/erros_fake_1000.csv)
```

Resultado esperado: 94 erros inseridos pelo gerador e 94 erros encontrados pelo validador.

O comando de comparação não deve apresentar nenhuma saída.

O gerador utiliza uma semente fixa (42), permitindo reproduzir as bases fictícias. O diretório `dados/fake/` não é versionado no Git, pois seus arquivos podem ser gerados novamente.

## Resultados

| Indicador | Resultado |
|---|---|
| Narrativas reais catalogadas | 20 |
| Fontes utilizadas | 15 |
| Municípios contemplados | 12 |
| Mesorregiões contempladas | 4 |
| Tipos de narrativas | 5 |
| Erros na validação inicial | 0 |
| Erros na validação final | 0 |
| Registros convertidos para JSON | 20 |
| Diferenças entre CSV e JSON | 0 |
| Erros detectados na base fictícia de 100 registros | 9 de 9 |
| Erros detectados na base fictícia de 1.000 registros | 94 de 94 |

### Distribuição das narrativas por tipo

![Distribuição por tipo](resultados/grafico_tipo.png)

### Distribuição das narrativas por mesorregião

![Distribuição por mesorregião](resultados/grafico_mesorregiao.png)

## Documentação dos resultados

- [Catálogo em CSV](dados/narrativas.csv)
- [Catálogo em JSON](dados/narrativas.json)
- [Formato da planilha](docs/formato_planilha.md)
- [Fontes consultadas](docs/fontes_consultadas.md)
- [Diário de desenvolvimento](docs/diario.md)
- [Fichamentos das leituras](docs/leituras.md)
- [Resumo dos resultados](resultados/resumo.md)
- [Relatório de estatísticas](resultados/estatisticas.txt)
- [Evidências dos testes](docs/evidencias/)

## Direitos autorais

O catálogo registra de dois a três trechos curtos de cada narrativa, acompanhados da identificação da fonte, observando o art. 46, inciso III, da Lei nº 9.610/1998, relativo à citação de passagens de obras para fins de estudo, crítica ou polêmica, na medida justificada para o fim a atingir.

A inclusão de uma narrativa no catálogo não implica autorização para a reprodução integral da obra original.

A legislação pode ser consultada em:

https://www.planalto.gov.br/ccivil_03/leis/l9610.htm

## Limitações

- O catálogo constitui uma amostra de 20 narrativas populares do Rio Grande do Norte.
- As narrativas são representadas por trechos curtos, e não por seus textos integrais.
- A classificação por tipo e público foi realizada por uma única pessoa.
- O validador não verifica automaticamente a fidelidade dos trechos, as licenças ou a correspondência entre município e mesorregião.
- A conferência integral dos trechos e das licenças permanece pendente.
- O catálogo ainda não foi incorporado ao banco de dados da plataforma Narrativas.
