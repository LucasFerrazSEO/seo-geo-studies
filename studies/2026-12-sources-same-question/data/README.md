# Fontes citadas por ChatGPT, Gemini e Perplexity na mesma pergunta: tipos de fonte em perguntas de mercado no Brasil (out. a dez. de 2026)

**Autor:** Lucas Ferraz (Lucas Ferraz SEO, Belo Horizonte, Brasil) · ORCID 0009-0004-1265-7226
**Estudo relacionado:** "Fontes que as IAs citam" (DOI 10.5281/zenodo.24620181), com outras perguntas, outra unidade de contagem e uma lista de classificação menor. Os percentuais dos dois não se comparam ponto a ponto.
**Protocolo de contagem:** 2.0 (2026-12-27) · **Licença:** CC BY 4.0

## Pergunta

Quando a mesma pergunta de mercado vai para ChatGPT, Gemini e Perplexity, o tipo de fonte citado muda?

## Amostra

- 6.368 respostas pela API, com busca na web disponível e sem forçar a busca, de 2026-10-15 a 2026-12-26;
- 6.325 respostas com ao menos uma fonte, a 837 perguntas, com 26.281 citações de domínio;
- modelos gpt-6-luna, gemini-3.8-flash e perplexity/sonar;
- 442 perguntas respondidas com fonte pelas três IAs, das quais 426 estão nos seis conjuntos com 15 perguntas ou mais.

## Contagem

A unidade é a pergunta. A presença de um tipo é a fração das repetições da pergunta em que ele apareceu, e o conjunto é a média das suas perguntas. Os conjuntos têm o mesmo peso na média geral e dentro de cada grupo. Uma resposta cita vários tipos, e os percentuais não somam 100.

Governo apareceu mais no ChatGPT do que no Gemini nos seis conjuntos, com diferença de 7,8 a 90,3 pontos percentuais. Em cinco deles, o intervalo de 95% (1.000 reamostragens das perguntas) ficou acima de zero.

## Sobreposição de sites

Cada resposta de uma IA foi comparada com cada resposta da outra, na mesma pergunta. `dominios_em_comum` é o número de domínios repetidos dividido pelo total de domínios distintos (índice de Jaccard). `lista_menor` divide pelo tamanho da lista mais curta e serve de conferência, porque o Gemini cita mais domínios por resposta. As linhas "outra rodada" comparam a IA com ela mesma e mostram a variação normal.

ChatGPT e Gemini tiveram 9,4% dos domínios em comum, Gemini e Perplexity 9,4%, ChatGPT e Perplexity 19,6% e as três juntas 3,3%. Em outra rodada da mesma IA, a faixa foi de 38,8% a 42,8%.

## Tipos de fonte

| Tipo (`tipo_fonte`) | O que entra |
|---|---|
| `site_de_empresa` | site de empresa, inclusive o blog, e todo site privado sem outro tipo, como página religiosa |
| `governo` | domínios oficiais de governo, justiça, legislativo e defensoria |
| `entidade_conselho` | conselho, ordem, associação e sociedade profissional |
| `diretorio_marketplace` | diretório, marketplace, agregador de ofertas e plataforma de avaliação |
| `imprensa` | veículo de notícias e portal jornalístico |
| `video` | plataforma de vídeo |
| `rede_social_forum` | rede social, fórum, comunidade e aplicativo de mensagem |
| `academia_pesquisa` | universidade, periódico e repositório científico |
| `lista_ranking_terceiro` | site dedicado a lista ou ranking |
| `documentacao_oficial` | documentação e ajuda de buscador, IA e plataforma |
| `wikipedia` | Wikipédia |

## Arquivos

- `mesmas-perguntas.csv`: presença de cada tipo nas três IAs, nas mesmas perguntas;
- `grupos.csv`: presença por grupo amplo de mercado e IA;
- `tipo-de-pergunta.csv`: perguntas que pedem um nome e perguntas informacionais;
- `sobreposicao.csv`: domínios em comum entre as IAs e entre rodadas da mesma IA, com intervalo de 95%;
- `dicionario.csv`: descrição das colunas.

## Anonimização

As perguntas foram escolhidas para medir páginas de projetos em que o autor trabalha. Os arquivos não trazem projeto, pergunta, domínio, cidade nem mercado de origem, e nenhuma linha vem de um projeto só. Por isso, as contagens não podem ser refeitas a partir destes arquivos.

## Limitações

- Padrão descritivo, sem inferência de causa;
- perguntas escolhidas para páginas específicas, sem representar o Brasil nem o mercado inteiro de cada grupo;
- em uma amostra de 200 citações contadas como site de empresa, 8 (4%) cabiam em outro tipo e outras 5 eram duvidosas, em uma única leitura;
- os sites medidos nos próprios projetos saíram da contagem, o que reduz a presença de site de empresa;
- o Claude ficou fora, porque a coleta não registrou as fontes citadas no texto;
- o resultado descreve a API, e a interface pode exibir outra lista, com diferença que pode ser grande no ChatGPT (arXiv 2609.00319).

## Estudos anteriores

A comparação de tipos de fonte entre IAs já existia em outros temas e idiomas. Ver arXiv 2609.00319 (saúde mental, 2026) e arXiv 2509.08919 (marcas e produtos, 2025). Eles contam citações, e estes arquivos contam presença por pergunta.

## Como citar

Ferraz, L. (2026). Fontes citadas por ChatGPT, Gemini e Perplexity na mesma pergunta: tipos de fonte em perguntas de mercado no Brasil (out. a dez. de 2026) [conjunto de dados]. Zenodo. https://doi.org/10.5281/zenodo.25692630
