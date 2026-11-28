# Formato das respostas do Google AI Mode por tipo de página e intenção de busca, 2026

Autor: Lucas Ferraz (ORCID 0009-0004-1265-7226)
Versão do dataset: 1.0 (protocolo de codificação 1.0)
Licença: Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)
Cobertura: 2026-09-02 a 2026-10-03, buscas em português do Brasil
Página do estudo: https://lucasferraz.com/estudos/quando-o-ai-mode-monta-tabela/

## Conteúdo

- `dados.csv`: 108 linhas, uma por página medida, UTF-8, separador vírgula, cabeçalho na primeira linha.
- `dicionario.csv`: descrição de cada variável e dos valores possíveis.

## Pergunta

Em que tipo de página e em que intenção de busca a resposta do Google AI Mode traz tabela, e que outros blocos aparecem na mesma resposta.

## Origem dos dados

Cada linha resume a última medição registrada para uma página de um único site de agência brasileira de SEO. Durante as medições, o formato da resposta do AI Mode e do AI Overview para a busca principal da página foi anotado em texto livre. Para este dataset, essas anotações foram lidas por script, sem alterar a base de origem, e codificadas à mão em variáveis fechadas.

Foram lidos 197 registros de medição de páginas do site. Saíram 87 por não descrever o formato da resposta e 2 por serem a mesma página de outro registro (fica o registro mais recente com formato descrito). Restaram 108 páginas, 106 delas com a variável principal codificável.

## Protocolo de codificação 1.0

- `tabela_ai_mode` é sim quando ao menos uma das consultas medidas para a página teve tabela no AI Mode.
- Descrição vaga ou que não fala dos blocos da resposta é nd, nunca não.
- Nas variáveis secundárias (`valor_em_reais`, `empresas_nomeadas`, `pergunta_de_volta`, `norma_de_conselho`), bloco não mencionado na anotação conta como não.
- `tabela_aio` é sem_aio quando o AI Overview foi anotado como ausente na SERP e nd quando o formato dele não foi anotado.
- `tema_tabela_ai_mode` classifica a primeira tabela descrita.
- A intenção vem do rótulo registrado para a palavra-chave principal da página (66 linhas). Sem rótulo, vale a regra de reserva pelo tipo de página (42 linhas). A coluna `fonte_intencao` separa as duas origens.
- Codificação feita por uma única pessoa, o autor, sem segunda codificação.

## Anonimização

O dataset não contém URL, palavra-chave, nome do site, nomes de empresas citadas nas respostas nem resultado de visibilidade do site medido. O identificador `id` é sequencial, atribuído depois de ordenar as linhas por tipo de página e data.

## Resultados principais

- Tabela no AI Mode em 56 de 106 páginas codificáveis (52,8%).
- Páginas de serviço e de segmento, 45 de 75 (60,0%). Artigos, glossário e ferramentas, 10 de 29 (34,5%).
- Intenção comercial, 42 de 72 (58,3%). Informacional, 9 de 24 (37,5%).
- Com valor em reais na resposta, 19 de 24 (79,2%). Sem valor em reais, 37 de 82 (45,1%).
- AI Overview com tabela em 2 de 30 casos com formato descrito.

## Limitações

- Um único site, com buscas escolhidas pelo trabalho desse site. Os números descrevem esse conjunto e não representam o AI Mode em geral.
- Tipos de página com menos de 10 linhas (glossário, ferramenta, institucional) não sustentam comparação.
- Anotações feitas em texto livre para outro fim e codificadas depois por uma única pessoa, sem medida de concordância.
- O AI Overview foi descrito em só 37 das 108 páginas.
- Cruzamentos são descritivos e não indicam causa.
- O formato do AI Mode muda com o tempo e com a conta usada. Cada linha vale para a data registrada.
