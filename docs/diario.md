
# Diário de desenvolvimento

## Sprint 1 — 23/11/2026 a 26/11/2026

### Objetivo

Definir e documentar o formato do catálogo de narrativas populares do Rio Grande do Norte, organizar o ambiente de desenvolvimento e realizar a coleta das 10 primeiras narrativas reais.

### Atividades realizadas

- Instalação e configuração do Git e do Python.
- Clonagem do repositório do projeto.
- Criação da branch `feature/formato-planilha`.
- Configuração do ambiente virtual Python (`.venv`).
- Instalação da biblioteca Matplotlib.
- Organização das pastas `dados`, `docs`, `scripts` e `resultados`.
- Criação dos arquivos `.gitignore` e `requirements.txt`.
- Análise dos protótipos da plataforma.
- Definição das 12 colunas do catálogo.
- Documentação da estrutura em `docs/formato_planilha.md`.
- Atualização do README.md.
- Criação da planilha no Google Planilhas.
- Configuração dos menus suspensos nas colunas `tipo`, `publico`, `mesorregiao` e `licenca`.
- Criação do arquivo `dados/modelo.csv` com três narrativas reais.
- Realização de commits e envio das alterações ao GitHub.
- Pesquisa e cadastramento das 10 primeiras narrativas.
- Criação do arquivo `docs/fontes_consultadas.md`.
- Teste de leitura do arquivo `dados/modelo.csv` utilizando o módulo `csv` do Python.
- Registro da evidência do teste em `docs/evidencias/s1_leitura_modelo_csv.png`.

### Decisões tomadas

- Utilizar o formato CSV para armazenar os dados do catálogo.
- Utilizar menus suspensos para padronizar os valores e reduzir erros de digitação.
- Separar as palavras-chave por ponto e vírgula.
- Utilizar trechos curtos das narrativas, acompanhados de referências bibliográficas.
- Classificar como `desconhecida` a licença das fontes cuja licença não foi identificada.
- Manter o arquivo `modelo.csv` com apenas três narrativas, conforme o plano de desenvolvimento.
- Priorizar narrativas de diferentes municípios e mesorregiões.
- Descartar a Lenda do Poço de Sant'Ana por possível duplicidade com a Lenda do Vaqueiro de Caicó.

### Dificuldades encontradas e soluções adotadas

| Dificuldade | Solução |
|---|---|
| Bloqueio da ativação do ambiente virtual pelo PowerShell. | Alteração temporária da política de execução para a sessão do terminal. |
| Textos extensos prejudicando a visualização da planilha. | Configuração do ajuste de texto para cortar o conteúdo visualmente, sem excluir os dados. |
| Dificuldade para identificar as licenças de algumas fontes. | Utilização do valor `desconhecida`. |
| Possibilidade de duplicidade entre narrativas. | Substituição de uma narrativa por outra de um município diferente. |
| Dificuldade para localizar referências bibliográficas completas. | Pesquisa em repositórios acadêmicos, publicações institucionais e portais culturais. |

### Resultados alcançados

- 12 colunas definidas e documentadas.
- 4 colunas com menus suspensos.
- 3 narrativas reais no arquivo modelo.csv.
- 10 narrativas cadastradas no Google Planilhas.
- 8 municípios contemplados.
- 4 mesorregiões contempladas.
- 10 fontes registradas, sendo 8 aproveitadas.
- Leitura bem-sucedida das três narrativas do modelo.csv, com acentuação correta e sem erros de execução.

#### Distribuição por mesorregião

| Mesorregião | Quantidade |
|---|---:|
| Leste | 5 |
| Central | 2 |
| Oeste | 2 |
| Agreste | 1 |
| Total | 10 |

### Pendências

- Conferir os trechos e as referências bibliográficas nas fontes.
- Compartilhar a planilha com o orientador.
- Realizar o commit da documentação final da Sprint 1.
- Abrir o Pull Request para a branch develop.

### Próximos passos — Sprint 2

- Ampliar o catálogo para 20 narrativas reais.
- Diversificar os tipos de narrativas cadastradas.
- Exportar o catálogo para `dados/narrativas.csv`.
- Desenvolver o script `scripts/validar.py`.
- Desenvolver o script `scripts/estatisticas.py`.
- Gerar gráficos e relatórios sobre os dados coletados.

---

## Sprint 2 — 27/11/2026 a 03/12/2026

### Objetivo

Ampliar o catálogo para 20 narrativas populares reais do Rio Grande do Norte, desenvolver um validador de arquivos CSV, gerar estatísticas sobre os dados coletados e revisar os códigos desenvolvidos pelos integrantes da equipe.

### Atividades realizadas

- Criação da branch `feature/catalogo-validador`.
- Pesquisa e cadastramento de mais 10 narrativas reais.
- Diversificação dos tipos de narrativas cadastradas.
- Atualização do arquivo `docs/fontes_consultadas.md`.
- Exportação do catálogo completo para `dados/narrativas.csv`.
- Criação do arquivo `dados/teste_validador.csv`, contendo oito narrativas e sete erros intencionais.
- Desenvolvimento do script `scripts/validar.py`.
- Implementação das cinco regras de validação: `vazio`, `nao_inteiro`, `fora_da_faixa`, `fora_da_lista` e `repetido`.
- Implementação da conferência do cabeçalho do CSV.
- Geração automática do relatório `resultados/erros_teste_validador.csv`.
- Realização dos testes de funcionamento do validador.
- Desenvolvimento do script `scripts/estatisticas.py`.
- Cálculo das quantidades e dos percentuais por tipo, público, mesorregião e licença.
- Contagem dos municípios diferentes.
- Geração de dois gráficos de barras utilizando Matplotlib.
- Geração do relatório `resultados/estatisticas.txt`.
- Conferência manual da quantidade de lendas no Google Planilhas.
- Registro das evidências dos testes.
- Realização de commits durante o desenvolvimento.
- Análise dos códigos do conversor e do verificador JSON desenvolvidos por Samuel.
- Análise do código do gerador de narrativas fictícias desenvolvido por Gleidson.

### Decisões tomadas

- Manter as 12 colunas definidas na Sprint 1.
- Separar o catálogo real dos arquivos utilizados para testes.
- Utilizar funções para organizar o código e evitar repetições.
- Utilizar o módulo `csv` para leitura e escrita dos arquivos.
- Utilizar `Counter` para realizar as contagens das categorias.
- Utilizar `set` para contabilizar os municípios sem duplicidades.
- Registrar os erros encontrados em um CSV com as colunas `linha`, `coluna` e `erro`.
- Utilizar gráficos de barras para representar as distribuições.
- Remover os títulos internos dos gráficos para utilização posterior no RCC.
- Realizar a revisão dos códigos dos colegas sem modificar suas branches.

### Dificuldades encontradas e soluções adotadas

| Dificuldade | Solução |
|---|---|
| Dificuldade para localizar narrativas de diferentes tipos. | Pesquisa em artigos, dissertações, livros e publicações culturais. |
| Dificuldade para identificar as licenças de algumas fontes. | Utilização do valor `desconhecida`. |
| Erro de função não definida durante o desenvolvimento do validador. | Inclusão da função de conferência dos números inteiros. |
| Necessidade de registrar os erros encontrados pelo validador. | Implementação da geração automática de um relatório CSV. |
| Necessidade de adequar os gráficos ao padrão solicitado. | Remoção dos títulos internos e atualização dos nomes dos arquivos. |
| Extensão duplicada no nome de um arquivo de evidência. | Renomeação do arquivo e conferência dos nomes antes do commit. |
| Pull Request do gerador ainda não aberto. | Revisão do código diretamente pela branch remota e preparação de um comentário para publicação posterior. |

### Resultados alcançados

- 20 narrativas reais cadastradas.
- 12 municípios contemplados.
- 4 mesorregiões contempladas.
- 5 tipos de narrativas cadastrados.
- 5 regras de validação implementadas.
- 7 dos 7 erros intencionais identificados corretamente.
- Leitura das três narrativas do arquivo `modelo.csv` sem erros de validação.
- Teste de cabeçalho inválido realizado com sucesso.
- Teste de execução sem argumentos realizado com sucesso.
- 2 gráficos de barras gerados.
- 1 relatório de estatísticas em TXT.
- Análise dos códigos dos dois integrantes da equipe realizada.

#### Distribuição por tipo

| Tipo | Quantidade | Percentual |
|---|---:|---:|
| Lenda | 10 | 50% |
| Conto | 3 | 15% |
| Causo | 3 | 15% |
| Mito | 2 | 10% |
| Cordel | 2 | 10% |
| Total | 20 | 100% |

#### Distribuição por mesorregião

| Mesorregião | Quantidade | Percentual |
|---|---:|---:|
| Leste | 9 | 45% |
| Central | 2 | 10% |
| Oeste | 7 | 35% |
| Agreste | 2 | 10% |
| Total | 20 | 100% |

#### Distribuição por público

| Público | Quantidade | Percentual |
|---|---:|---:|
| Livre | 10 | 50% |
| Juvenil | 9 | 45% |
| Infantil | 1 | 5% |
| Adulto | 0 | 0% |
| Total | 20 | 100% |

#### Distribuição por licença

| Licença | Quantidade | Percentual |
|---|---:|---:|
| desconhecida | 15 | 75% |
| direitos_reservados | 4 | 20% |
| cc_by | 1 | 5% |
| Total | 20 | 100% |

### Revisão dos integrantes da equipe

#### Samuel — Conversor e verificador JSON

Foi realizada a análise dos arquivos `scripts/converter.py` e `scripts/verificar_json.py` da branch `feature/conversor-verificador`.

Os códigos apresentam compatibilidade com a estrutura do catálogo. Foram identificadas possibilidades de melhoria na conferência dos tipos dos dados e no código de saída do verificador quando são encontradas diferenças.

#### Gleidson — Gerador de narrativas fictícias

Foi realizada a análise do arquivo `scripts/gerar_fake.py` da branch `feature/gerador-base`.

O gerador utiliza as 12 colunas e os valores permitidos definidos para o catálogo. Foram sugeridas melhorias relacionadas à quantidade configurável de narrativas, à utilização de uma semente aleatória e à inserção de erros intencionais acompanhados de um gabarito.

A publicação da revisão permanece pendente, pois o Pull Request ainda não foi aberto.

### Evidências registradas

- `docs/evidencias/s2_teste_validador.png`
- `docs/evidencias/s2_teste_estatisticas.png`
- `docs/evidencias/s2_conferencia_manual.png`

### Arquivos produzidos

- `dados/narrativas.csv`
- `dados/teste_validador.csv`
- `scripts/validar.py`
- `scripts/estatisticas.py`
- `resultados/erros_teste_validador.csv`
- `resultados/estatisticas.txt`
- `resultados/grafico_tipo.png`
- `resultados/grafico_mesorregiao.png`

### Pendências

- Confirmar a publicação da revisão do Pull Request do Samuel.
- Publicar a revisão do Gleidson após a abertura do Pull Request.
- Finalizar a documentação da Sprint 2.
- Enviar a branch `feature/catalogo-validador` ao GitHub.
- Abrir o Pull Request para a branch `develop`.

### Próximos passos — Sprint 3

- Executar o validador sobre o catálogo completo.
- Realizar testes de integração com o conversor e o verificador JSON.
- Realizar testes de integração com o gerador de narrativas fictícias.
- Comparar os erros identificados pelo validador com o gabarito do gerador, quando disponível.
- Registrar os resultados e as evidências dos testes de integração.
- Organizar os resultados para utilização no RCC.

## Sprint 3 — Integração, testes e documentação final (04/12 a 10/12/2026)

### Objetivos

- Integrar os programas desenvolvidos pelos integrantes da equipe.
- Validar o catálogo completo de narrativas populares do RN.
- Converter o catálogo de CSV para JSON e verificar a equivalência dos dados.
- Avaliar o funcionamento do validador com bases fictícias de diferentes tamanhos.
- Consolidar os resultados e atualizar a documentação do projeto.

### Atividades realizadas

- Conclusão da entrega da Sprint 2 por meio do Pull Request #6, integrado à branch `develop`.
- Integração dos códigos do conversor, do verificador JSON e do gerador de narrativas fictícias.
- Criação da branch `feature/integracao` para a entrega da Sprint 3.
- Validação do catálogo completo de 20 narrativas.
- Registro do relatório de validação anterior à conferência final.
- Conversão do catálogo de CSV para JSON.
- Verificação da equivalência entre os registros do CSV e do JSON.
- Geração de bases fictícias com 100 e 1.000 narrativas, utilizando a semente aleatória 42.
- Comparação dos relatórios do validador com os gabaritos produzidos pelo gerador.
- Registro das evidências dos testes de integração.
- Elaboração do arquivo `resultados/resumo.md`.
- Atualização do README com requisitos, instruções de execução, resultados e limitações do projeto.
- Reprodução dos testes em um diretório de trabalho separado, com um novo ambiente virtual.
- Consolidação dos resultados e conclusão da escrita do RCC.

### Resultados obtidos

| Indicador | Resultado |
|---|---:|
| Narrativas reais catalogadas | 20 |
| Fontes utilizadas | 15 |
| Municípios contemplados | 12 |
| Mesorregiões contempladas | 4 |
| Tipos de narrativas | 5 |
| Erros no catálogo antes da conferência final | 0 |
| Erros no catálogo após a conferência final | 0 |
| Narrativas convertidas para JSON | 20 |
| Diferenças entre CSV e JSON | 0 |
| Erros identificados na planilha de teste | 7 de 7 |
| Erros identificados na base fictícia de 100 narrativas | 9 de 9 |
| Erros identificados na base fictícia de 1.000 narrativas | 94 de 94 |

### Testes de integração

O validador realizou a leitura das 20 narrativas do catálogo real sem identificar erros nas regras implementadas.

O conversor produziu um arquivo JSON com as 20 narrativas. O verificador confirmou a equivalência dos registros entre os dois formatos, sem identificar diferenças.

Na base fictícia de 100 narrativas, foram inseridos 9 erros intencionais, todos identificados pelo validador.

Na base fictícia de 1.000 narrativas, foram inseridos 94 erros intencionais, também identificados integralmente.

A comparação dos relatórios de erros com os respectivos gabaritos, utilizando o comando `Compare-Object` do PowerShell, não apresentou divergências.

### Teste de reprodução dos resultados — 10/12/2026

Foi criado um diretório de trabalho separado a partir da branch `develop`, utilizando o recurso `git worktree`, para testar as instruções de execução do README em um novo ambiente virtual.

Durante a configuração, foi identificada uma dificuldade relacionada à disponibilidade do comando `python` no PATH do Windows. O problema foi contornado utilizando o executável do Python do ambiente virtual original para criar o novo ambiente.

As dependências foram instaladas com sucesso por meio do arquivo `requirements.txt`.

Ambiente utilizado:

- Sistema operacional: Windows.
- Terminal: PowerShell.
- Python: 3.15.2.
- Matplotlib: 3.11.2.

Foram executados novamente os testes de validação, geração de estatísticas, conversão para JSON, verificação dos dados e geração e validação das bases fictícias.

Todos os testes reproduziram os resultados esperados.

O requisito de disponibilidade do Python no PATH foi acrescentado ao README.

### Evidências registradas

- `docs/evidencias/s3_validacao_catalogo_real.png`
- `docs/evidencias/s3_conversao_verificacao_json.png`
- `docs/evidencias/s3_teste_fake_100.png`
- `docs/evidencias/s3_teste_fake_1000.png`

### Arquivos produzidos ou atualizados

- `dados/narrativas.json`
- `resultados/erros_narrativas_antes.csv`
- `resultados/erros_narrativas.csv`
- `resultados/erros_fake_100.csv`
- `resultados/erros_fake_1000.csv`
- `resultados/resumo.md`
- `README.md`
- `docs/diario.md`

As bases fictícias e seus gabaritos permanecem na pasta `dados/fake/`, ignorada pelo Git, podendo ser reproduzidos por meio do gerador.

### Limitações identificadas

- A ausência de erros de validação não garante a exatidão histórica ou cultural das narrativas.
- A conferência integral dos trechos e das condições de licenciamento das fontes permanece como possibilidade de trabalho futuro.
- O catálogo apresenta uma quantidade limitada de narrativas e não contempla todos os municípios do Rio Grande do Norte.
- Os resultados dos testes com bases fictícias correspondem aos erros inseridos pelo gerador nas condições testadas.

### Pendências finais

- Confirmação da publicação da revisão do Pull Request #4, do Samuel.
- Publicação do comentário de revisão e dos resultados dos testes de integração no Pull Request #5, do Gleidson, em 10/12/2026, após a integração.
- Realizar a conferência final dos arquivos da Sprint 3.
- Registrar os commits finais.
- Enviar a branch `feature/integracao` ao GitHub.
- Abrir o Pull Request para a branch `develop`.
- Comunicar a entrega à equipe e ao orientador.