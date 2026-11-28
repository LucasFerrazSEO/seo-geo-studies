# O que trava sites de empresas de serviço: cinco categorias de problema em 142 sites auditados, 2024 a 2026

Autor: Lucas Ferraz (ORCID 0009-0004-1265-7226)
Versão do dataset: 1.0 (protocolo de contagem 1.0)
Licença: Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)
Cobertura: auditorias entregues de janeiro de 2024 a setembro de 2026, sites de empresas de serviço no Brasil
Página do estudo: https://lucasferrazseo.com/blog/benchmark/erros-em-sites-de-empresas/

## Conteúdo

- `dados.csv`: 5 linhas, uma por categoria de problema, UTF-8, separador vírgula, cabeçalho na primeira linha.
- `dicionario.csv`: descrição de cada variável e dos valores possíveis.
- `README.md`: este arquivo.

## Pergunta

Quais problemas aparecem na primeira auditoria completa de sites de empresas de serviço (prestadores, escritórios, clínicas, empresas B2B) e em quantos sites cada um aparece.

## Amostra e período

Inventário das auditorias completas entregues pela Lucas Ferraz SEO de janeiro de 2024 a setembro de 2026: 186 auditorias em 142 sites distintos.

- Entra: auditoria com domínio, data de entrega e relatório final arquivado. Revisão do mesmo site só entra no total de auditorias quando gerou diagnóstico completo novo.
- Não entra: análise comercial rápida, proposta sem execução e verificação isolada de ferramenta.
- As contagens por categoria usam só a primeira auditoria de cada site (142 auditorias). As outras 44 auditorias são revisões de sites já contados e ficam fora das contagens por categoria.

## Categorias contadas (protocolo 1.0)

Cada site conta uma vez por categoria, quando a primeira auditoria registrou ao menos uma ocorrência dela. Um site pode entrar em várias categorias, então as linhas não somam 142.

| Categoria | Definição | Sites | % de 142 |
|---|---|---|---|
| Indexação | páginas que deveriam aparecer na busca e estavam fora do índice ou impedidas de entrar nele | 47 | 33,1 |
| Páginas comerciais sem escopo | páginas de serviço que não diziam escopo, diferenciais ou critérios de contratação | 89 | 62,7 |
| Autoria | autoria ausente ou insuficiente nas páginas e artigos | 76 | 53,5 |
| Divergência de dados | informações institucionais, contatos e canais externos diferentes entre si | 63 | 44,4 |
| Conteúdo genérico | conteúdo genérico repetido sem evidência própria | 58 | 40,8 |

Fonte das contagens: planilha de projetos, relatórios finais e pastas de evidências da agência, contadas pelo autor em outubro de 2026. Os percentuais são derivados (sites com ocorrência divididos por 142).

## Anonimização

O dataset publica só contagens agregadas por categoria. Não contém domínio, nome de empresa, segmento, cidade nem data de cada auditoria. Nenhum cliente é identificável a partir dele.

## Limitações

- A amostra é a carteira de auditorias de uma única agência. Ela não representa todos os sites brasileiros nem todas as empresas de serviço. Ela reúne sites que chegaram a uma auditoria contratada, o que pode deixar as contagens acima das de um site qualquer.
- A contagem foi feita por uma única pessoa, o autor, sem segunda codificação nem medida de concordância.
- As cinco categorias foram definidas no nível da categoria. Não há livro de códigos item a item publicado; a fronteira entre categorias vizinhas (por exemplo, conteúdo genérico e página comercial sem escopo) depende do julgamento do auditor.
- O dado publicado é agregado. Não há dado por site, então não é possível calcular quantos sites tinham várias categorias ao mesmo tempo nem quantos não tinham nenhuma.
- As auditorias cobrem 33 meses. Mudanças do Google e das ferramentas de busca nesse período não foram separadas.
- A contagem descreve o que foi encontrado. Ela não mede o efeito de cada problema em posição, tráfego ou pedidos de orçamento.

## Como citar

FERRAZ, Lucas. O que trava sites de empresas de serviço: cinco categorias de problema em 142 sites auditados, 2024 a 2026. Versão 1.0. Zenodo, 2026. https://doi.org/10.5281/zenodo.24638359
