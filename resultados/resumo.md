# Resumo dos resultados — Sprint 3

## Resultados da integração

| O que foi feito | Resultado |
|---|---|
| Narrativas no catálogo | 20 narrativas, de 12 municípios e 15 fontes distintas |
| Tipo mais frequente | Lenda (10) |
| Mesorregião com mais narrativas | Leste (9) |
| Mesorregiões com menos narrativas | Central (2) e Agreste (2) |
| Erros na planilha real antes da correção | 0 |
| Erros após a validação final | 0 |
| JSON gerado e verificado | 20 narrativas, 0 diferenças |
| Base fictícia de 100: erros inseridos / encontrados | 9 / 9 |
| Base fictícia de 1.000: erros inseridos / encontrados | 94 / 94 |

## Validação do catálogo real

O validador não identificou erros na planilha real.
Portanto, não foi necessário realizar correções
decorrentes da validação automática.

## Testes com bases fictícias

Os relatórios produzidos pelo validador foram
comparados com os gabaritos produzidos pelo gerador
de narrativas fictícias.

Nas duas bases testadas, todos os erros inseridos
intencionalmente foram identificados, sem divergências
entre os relatórios e os respectivos gabaritos.

## Conversão para JSON

O catálogo foi convertido do formato CSV para JSON
pelo conversor desenvolvido por Samuel.

O programa de verificação confirmou a presença dos
20 registros nos dois arquivos, sem diferenças.

## Estatísticas

O relatório completo está disponível em
[estatisticas.txt](estatisticas.txt).

### Distribuição por tipo

![Distribuição por tipo](grafico_tipo.png)

### Distribuição por mesorregião

![Distribuição por mesorregião](grafico_mesorregiao.png)

## Limitações

- O catálogo representa uma amostra de 20 narrativas.
- As narrativas são representadas por trechos curtos.
- A classificação por tipo e público foi realizada
  por uma única pessoa.
- O validador não verifica automaticamente os trechos,
  as licenças ou a correspondência entre município
  e mesorregião.
- A conferência integral dos trechos e das licenças
  permanece pendente.