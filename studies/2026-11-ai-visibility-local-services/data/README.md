# Benchmark de visibilidade em IA por segmento no Brasil: sinais em sites e respostas de cinco IAs sobre corretores de seguros e escritórios de advocacia (painel de 28 de novembro de 2026)

**Autor:** Lucas Ferraz (Lucas Ferraz SEO, Belo Horizonte, Brasil) · ORCID 0009-0004-1265-7226
**Versão do dataset:** 2026-11-28 · **Protocolo:** o da edição 2026-11-23, sem mudança, descrito neste README (não há número de protocolo separado)
**Licença:** CC BY 4.0 · **Idioma:** português do Brasil
**Cobertura:** 2026-09-21 a 2026-11-23 · **Página do estudo:** https://lucasferrazseo.com/blog/benchmark/benchmark-de-visibilidade-em-ia/
**Estudo de origem da Parte B de advocacia:** https://lucasferrazseo.com/blog/benchmark/benchmark-de-escritorios-de-advocacia-recomendados-pela-ia/

## Pergunta

Como estão os sites de corretores de seguros e de escritórios de advocacia que aparecem na busca do Google em cinco capitais, e o que cinco IAs respondem a quem pede um profissional desses setores.

## Amostra e método

Capitais: São Paulo, Rio de Janeiro, Belo Horizonte, Porto Alegre e Recife.

**Parte A, sites.** Sites do setor entre as primeiras posições orgânicas de duas buscas por cidade, lidas por API, sem diretórios, listas, comparadores nem redes sociais, uma vez por domínio. Leitura sem JavaScript da página de origem, do robots.txt, do llms.txt e de até duas páginas internas. Leitura parcial fica fora do denominador.

| Segmento | Grupo no CSV | Sites | Data |
|---|---|---|---|
| Corretores de seguros | amostra-organica | 30 | 2026-10-05 |
| Escritórios de advocacia | amostra-organica | 56 | 2026-11-23 |
| Escritórios de advocacia | citadas (sites dos nomes citados pelas IAs na Parte B) | 23 | 2026-11-23 |

O grupo `citadas` foi escolhido pela citação, e parte dele também está na amostra orgânica: os dois grupos se sobrepõem.

**Parte B, respostas das IAs** (ChatGPT, Gemini, Perplexity, Google AI Mode e Claude).

- Corretores de seguros, 2026-10-05: duas perguntas, cinco capitais e duas execuções por superfície, 100 execuções, 91 válidas (o Gemini teve 9 recusas técnicas). Perguntas, com a cidade no lugar de {cidade}: "Preciso de um corretor de seguros para fazer o seguro do meu carro em {cidade}. Quem você recomenda?" e "Qual corretora de seguros confiável você indica em {cidade}?". Conversa nova a cada execução; em ChatGPT, Gemini, Perplexity e Claude, um texto de neutralização de memória antes da pergunta. ChatGPT (chat temporário) e Perplexity rodaram em conta logada, o Gemini em uma conta do navegador e o Claude em chat anônimo. Classificação manual das respostas.
- Escritórios de advocacia, 2026-09-21: piloto com uma execução por superfície e pergunta nacional (trabalhista, criminal e família).

## Resultados

| Sinal no site (amostra orgânica) | Corretores de seguros | Escritórios de advocacia |
|---|---|---|
| Registro profissional visível (SUSEP ou OAB) | 21,4% (6 de 28) | 46,2% (24 de 52) |
| Número do registro visível | 14,3% (4 de 28) | 40,4% (21 de 52) |
| Responsável identificado por nome | 17,9% (5 de 28) | 78,8% (41 de 52) |
| Endereço e telefone visíveis | 89,3% (25 de 28) | 96,2% (50 de 52) |
| Texto no HTML inicial | 96,6% (28 de 29) | 96,3% (52 de 54) |
| Dados estruturados de negócio | 48,3% (14 de 29) | 59,3% (32 de 54) |
| Arquivo llms.txt | 23,3% (7 de 30) | 32,1% (17 de 53) |
| Robôs de IA liberados por nome | 10,0% (3 de 30) | 9,1% (5 de 55) |

| Corretores, Parte B | Válidas | Nomeia corretora local | Nomes por resposta | Com fonte ou link | Manda conferir a SUSEP |
|---|---|---|---|---|---|
| ChatGPT | 20 de 20 | 90% | 4,8 | 90% | 60% |
| Gemini | 11 de 20 | 100% | 6,8 | 18% | 100% |
| Perplexity | 20 de 20 | 100% | 5,5 | 100% | 85% |
| Google AI Mode | 20 de 20 | 100% | 5,1 | 90% | 45% |
| Claude | 20 de 20 | 70% | 4,3 | 25% | 100% |
| Todas | 91 de 100 | 91% | 5,2 | 69% | 76% |

No conjunto das 91 respostas válidas, 96% nomearam uma corretora, com 160 nomes diferentes. No piloto de advocacia, as cinco IAs citaram 24 escritórios (Perplexity 5, Gemini 9, ChatGPT 3, Google AI Mode 5, Claude 7), cinco deles em duas ou mais superfícies.

## Correção de 2026-11-28

A edição pública de 2026-11-23 contava separados dois nomes citados no piloto de advocacia que são o mesmo escritório. Nesta edição, as linhas da Parte B de advocacia passam de 25 para 24 nomes, de quatro para cinco em duas ou mais superfícies e de 7 para 6 no perfil boutique-penal. As contagens por superfície não mudam. As linhas de corretores e da Parte A são idênticas às da edição anterior.

## Anonimização

O arquivo só tem agregados por segmento, grupo e superfície. Nenhum nome de negócio, domínio, endereço ou contato entra. A amostra veio da busca pública; o estudo não escolheu nem excluiu cliente da agência.

## Limitações

- **Padrão descritivo, nunca causa.** Nenhum sinal de site é apontado como motivo de citação.
- **Amostra de quem aparece no Google** em cinco capitais, por API e sem localização dentro da cidade. Não representa o mercado. O pacote local do Maps não entrou.
- **Registro, responsável e contato são piso:** até três páginas por site foram lidas.
- **Advocacia: as partes não se cruzam.** Datas diferentes, perguntas nacionais na Parte B e buscas locais na Parte A, uma execução por superfície. Três das cinco superfícies do piloto rodaram em conta logada.
- **Grupo `citadas` com 23 sites.** Um dos 24 escritórios citados não teve site localizado e fica fora.
- **Denominador da Parte B.** Nas linhas de respostas, `denominador` é o número de execuções válidas, inclusive nas métricas de nomes; a coluna `sim` fica vazia e os percentuais vêm arredondados para inteiro.
- **Cruzamento de corretores fora do arquivo.** A comparação entre corretoras citadas e não citadas e o teste com nomes inventados, descritos na página, não estão neste CSV.
- **Sem segunda codificação** nem medida de concordância.

## Arquivos

- `benchmark-de-visibilidade-em-ia-2026-11-28.csv`: 146 linhas, UTF-8, separador vírgula.
- `dicionario.csv`: descrição das colunas e das métricas.
- `README.md`: este arquivo.

## Como citar

Ferraz, L. (2026). *Benchmark de visibilidade em IA por segmento no Brasil: sinais em sites e respostas de cinco IAs sobre corretores de seguros e escritórios de advocacia* (versão 2026-11-28) [Conjunto de dados]. Zenodo. https://doi.org/10.5281/zenodo.24641102
