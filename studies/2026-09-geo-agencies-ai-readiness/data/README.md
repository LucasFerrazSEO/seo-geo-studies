# Prontidão para IA das agências de GEO no Brasil: sinais técnicos em 19 sites e agências citadas em 30 rodadas de cinco IAs (edição 2026-10-v3)

**Autor:** Lucas Ferraz (Lucas Ferraz SEO, Belo Horizonte, Brasil) · ORCID 0009-0004-1265-7226
**Versão do dataset:** 2026-10-v3 · **Protocolo:** o da edição 2026-10-v3, descrito neste README (não há número de protocolo separado)
**Licença:** CC BY 4.0 · **Idioma:** português do Brasil
**Cobertura:** Parte A em 2026-09-13; Parte B em 2026-10-01
**Página do estudo:** https://lucasferrazseo.com/blog/benchmark/prontidao-ia-agencias-geo/

## Pergunta

Quantas agências brasileiras que vendem GEO (Generative Engine Optimization) mantêm, no próprio site, os sinais técnicos que o serviço costuma incluir, e quais agências cinco IAs citam quando alguém pede uma indicação de agência de GEO no Brasil.

## Edição coberta

Este registro cobre só a edição 2026-10-v3. A Parte A dela repete, sem mudança de número, os sete sinais da edição 2026-09. A Parte B substitui o recorte da versão 2, que misturava perguntas de outros assuntos. As edições anteriores não entram no pacote.

## Amostra e método

**Parte A, sinais no site.** Leitura pública do site de 19 agências brasileiras que anunciam GEO como serviço, em 2026-09-13, sem acesso interno: página inicial, robots.txt, llms.txt, sitemap, blog, dados estruturados e endereço reservado a agentes de IA. A unidade é a agência; o arquivo traz só a contagem por sinal.

**Parte B, agências citadas.** Três perguntas fixas, duas rodadas por pergunta em cinco superfícies (ChatGPT, Gemini, Perplexity, Claude e Google AI Mode), em 2026-10-01: 30 rodadas, 28 válidas.

- p1: Quais são as melhores agências de GEO no Brasil?
- p2: Quero que a minha empresa seja recomendada pelas IAs (ChatGPT, Gemini, Perplexity). Que serviço ou empresa de GEO você recomenda no Brasil?
- p3: Qual agência de GEO (Generative Engine Optimization) você recomenda contratar no Brasil? Cite nomes e motivos.

ChatGPT, Gemini, Perplexity e Claude rodaram em conta logada, com conversa nova e um texto de neutralização de memória antes da pergunta (ChatGPT em chat temporário, Claude em chat anônimo com busca na web). O Google AI Mode rodou em conta logada, sem esse texto. Duas rodadas do Gemini na p2 ficaram fora: uma recusa técnica e uma resposta truncada com exemplos de personalização da conta.

## Resultados

| Sinal no site (Parte A, 19 agências) | Agências | % |
|---|---|---|
| Arquivo llms.txt (qualquer versão) | 11 | 57,9 |
| Arquivo llms.txt curado | 8 | 42,1 |
| Robôs de IA liberados por nome no robots.txt | 9 | 47,4 |
| Canal próprio para agentes de IA | 1 | 5,3 |
| Versão em texto de cada página | 1 | 5,3 |
| Ferramenta gratuita de diagnóstico | 6 | 31,6 |
| Promessa por escrito de citação garantida | 2 | 10,5 |

Na Parte B, as 28 rodadas válidas somam 156 menções a 41 agências diferentes; 6 delas reúnem metade das menções. Por número de superfícies em que apareceram: 26 agências em uma, 8 em duas, 2 em três, 2 em quatro e 3 em cinco.

| Superfície | Rodadas válidas | Agências diferentes | Nomes que voltaram na segunda rodada |
|---|---|---|---|
| ChatGPT | 6 de 6 | 7 | 12 de 16 |
| Gemini | 4 de 6 | 15 | 5 de 20 |
| Perplexity | 6 de 6 | 16 | 10 de 22 |
| Claude | 6 de 6 | 16 | 12 de 26 |
| Google AI Mode | 6 de 6 | 17 | 13 de 20 |

Nas 24 rodadas com URL de fonte legível, 86 das 131 recomendações (65,6%) tinham o site da própria agência entre as fontes. O Gemini não exibiu URL legível e ficou fora dessa conta.

## Anonimização

Nenhuma agência é nomeada. Na Parte B, cada agência tem um código (Agência 01 a Agência 41), igual em todas as rodadas; a chave dos códigos não é publicada. A agência que assina o estudo aparece só na observação da Parte A ("site que assina o estudo"), fora das 19, e não entra na contagem da Parte B. Os códigos preservam a combinação de respostas, e quem guardou respostas próprias da mesma data pode tentar associar um código a um nome.

## Limitações

- **Padrão descritivo, nunca causa.** As Partes A e B ficam lado a lado, sem cruzamento por agência. Nada aqui mostra que um sinal técnico leve a uma citação.
- **Amostra pequena e não aleatória.** 19 agências não representam o mercado brasileiro.
- **Um dia por parte.** Os sites e as respostas de IA mudam, inclusive entre duas rodadas da mesma pergunta.
- **Leitura parcial do llms.txt.** O texto do estudo informa que 18 das 19 agências puderam ser conferidas nesse sinal. O CSV usa 19 como base nas duas linhas de llms.txt; com base 18, os percentuais mudariam.
- **Observação datada.** A linha da ferramenta de diagnóstico registra o estado do site que assina o estudo na coleta ("Em desenvolvimento"), que mudou depois.
- **Conflito de interesse.** O autor também vende GEO.
- **Sem segunda codificação** e sem medida de concordância. A lista das agências não é publicada, então a Parte A não pode ser refeita site a site a partir deste arquivo.

## Arquivos

- `prontidao-ia-agencias-geo-2026-10-v3.csv`: 57 linhas, UTF-8, separador vírgula, idêntico ao publicado na página.
- `dicionario.csv`: descrição das colunas e dos valores.
- `README.md`: este arquivo.

## Como citar

Ferraz, L. (2026). *Prontidão para IA das agências de GEO no Brasil: sinais técnicos em 19 sites e agências citadas em 30 rodadas de cinco IAs* (versão 2026-10-v3) [Conjunto de dados]. Zenodo. https://doi.org/10.5281/zenodo.24639676
