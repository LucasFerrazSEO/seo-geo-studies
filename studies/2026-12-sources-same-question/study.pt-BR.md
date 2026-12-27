> Texto publicado em https://lucasferraz.com/estudos/fontes-citadas-por-chatgpt-gemini-e-perplexity/. O mesmo artigo está em PDF no [registro do Zenodo](https://zenodo.org/records/25693725).

# Fontes citadas por ChatGPT, Gemini e Perplexity na mesma pergunta

## Resumo

O estudo de Lucas Ferraz comparou, pela API, o tipo de fonte citado por ChatGPT, Gemini e Perplexity em perguntas de mercado brasileiras, de outubro a dezembro de 2026. Nas mesmas perguntas, sites de governo apareceram em 43,7% das respostas do ChatGPT, 30,8% das do Perplexity e 11,2% das do Gemini, que citou mais imprensa e vídeo.

## Principais pontos

- Nas mesmas 426 perguntas, o ChatGPT citou site de governo em 43,7% das respostas, o Perplexity em 30,8% e o Gemini em 11,2%;
- O Gemini citou imprensa em 25,1% das respostas e vídeo em 11,7%, contra 4,7% e 0,5% no ChatGPT;
- Para a mesma pergunta, ChatGPT e Gemini tiveram 9,4% dos sites citados em comum, enquanto o ChatGPT comparado com outra rodada dele mesmo teve 42,8%;
- Em advocacia, o Perplexity citou governo em 53,5% das respostas e entidade profissional em 38,3%;
- Perguntas informacionais trouxeram mais governo do que perguntas que pedem um nome de empresa, nas três IAs;
- O estudo é descritivo, mede a API e não a tela, usa perguntas escolhidas para páginas específicas e não prova causa.

## O tipo de fonte muda quando a mesma pergunta vai para outra IA?

**O tipo de fonte muda bastante entre ChatGPT, Gemini e Perplexity, mesmo com a pergunta mantida igual.** Comparei as três nas perguntas que todas responderam com fonte, reunidas em seis conjuntos de mercados diferentes. Cada conjunto tem o mesmo peso na média, para que o maior não decida o resultado sozinho.

| Tipo de fonte | ChatGPT | Gemini | Perplexity |
| --- | --- | --- | --- |
| Site de empresa | 74,8% | 92,7% | 74,6% |
| Governo | 43,7% | 11,2% | 30,8% |
| Diretório e marketplace | 30,9% | 39,6% | 24,4% |
| Entidade e conselho profissional | 12,2% | 3,7% | 7,5% |
| Imprensa | 4,7% | 25,1% | 8,0% |
| Rede social e fórum | 2,9% | 11,7% | 6,7% |
| Vídeo | 0,5% | 11,7% | 0,0% |

Presença média por pergunta, em respostas com ao menos uma fonte. Base de 426 perguntas. Uma resposta cita vários tipos, e as colunas não somam 100.

O Gemini cita mais domínios por resposta, de 5,6 a 7,9 conforme o conjunto, contra 1,5 a 3,9 no ChatGPT e 1,6 a 4,5 no Perplexity. Lista maior aumenta a chance de qualquer tipo aparecer, o que pode explicar parte da vantagem dele em imprensa, vídeo e diretório. **No governo o efeito vai na direção contrária.** O Gemini tem a lista mais longa e, ainda assim, a menor presença.

A diferença não vem de um mercado só. O ChatGPT citou governo mais do que o Gemini nos seis conjuntos, com distância de 7,8 a 90,3 pontos percentuais. Em cinco deles, o intervalo de 95% ficou acima de zero.

> Nas mesmas 426 perguntas de mercado, sites de governo apareceram em 43,7% das respostas do ChatGPT, 30,8% das do Perplexity e 11,2% das do Gemini, pela API, de outubro a dezembro de 2026.

## As três IAs citam os mesmos sites?

**ChatGPT, Gemini e Perplexity repetem poucos sites entre si, mesmo quando a pergunta é igual.** A tabela compara os domínios de uma resposta com os de outra. Para saber quanto da diferença é variação normal, comparei também cada IA com outra rodada dela mesma.

| Comparação | Sites em comum | Intervalo de 95% | Parte da lista menor que se repete |
| --- | --- | --- | --- |
| ChatGPT e Gemini | 9,4% | 8,7% a 10,3% | 25,8% |
| Gemini e Perplexity | 9,4% | 8,6% a 10,3% | 26,8% |
| ChatGPT e Perplexity | 19,6% | 17,4% a 21,6% | 34,6% |
| As três juntas | 3,3% | 2,8% a 3,7% | 13,5% |
| ChatGPT em outra rodada | 42,8% | 40,1% a 45,6% | 61,9% |
| Gemini em outra rodada | 38,8% | 36,9% a 40,6% | 62,7% |
| Perplexity em outra rodada | 39,9% | 37,5% a 42,6% | 58,7% |

Sites em comum é o número de domínios repetidos dividido pelo total de domínios distintos das listas. A última coluna divide pelo tamanho da lista mais curta, porque o Gemini cita mais sites e isso, sozinho, já reduz a primeira medida.

**Parte da diferença entre as IAs é instabilidade de cada uma.** A mesma IA, com a mesma pergunta, repete cerca de 60% da lista mais curta de uma rodada para outra. Na troca de uma IA por outra, a repetição cai para uma faixa de 26% a 35%. Por isso, eu não tiro conclusão de uma resposta só, nem uso o resultado de uma IA para descrever outra. O mesmo padrão aparece quando o objeto é a empresa recomendada, como mostrei em [quanto as IAs discordam entre si](https://lucasferraz.com/blog/quanto-as-ias-discordam-entre-si/).

## Em quais mercados o governo aparece mais?

**Advocacia e saúde concentraram a maior presença de governo e de entidade profissional.** A tabela junta os conjuntos em cinco grupos amplos e mostra só os cruzamentos com dois conjuntos ou mais.

| Grupo | IA | Perguntas | Governo | Entidade e conselho | Diretório | Site de empresa |
| --- | --- | --- | --- | --- | --- | --- |
| Advocacia | Perplexity | 121 | 53,5% | 38,3% | 4,7% | 56,9% |
| Saúde | ChatGPT | 42 | 37,1% | 60,1% | 25,1% | 71,3% |
| Saúde | Perplexity | 55 | 53,2% | 12,0% | 28,1% | 49,0% |
| Serviços ao consumidor | ChatGPT | 116 | 31,2% | 4,1% | 34,5% | 87,0% |
| Serviços ao consumidor | Gemini | 78 | 2,2% | 0,0% | 49,8% | 99,4% |
| Serviços ao consumidor | Perplexity | 108 | 29,6% | 0,8% | 7,2% | 94,6% |
| Varejo e distribuição | ChatGPT | 231 | 15,5% | 3,2% | 40,5% | 76,6% |
| Varejo e distribuição | Gemini | 272 | 4,2% | 5,1% | 50,7% | 90,5% |
| Varejo e distribuição | Perplexity | 221 | 5,4% | 0,1% | 29,6% | 77,3% |
| Informação e conteúdo | ChatGPT | 209 | 32,5% | 8,0% | 19,3% | 72,2% |
| Informação e conteúdo | Gemini | 157 | 15,7% | 8,1% | 33,8% | 96,3% |

As perguntas desta tabela não são as mesmas em todas as IAs, então ela descreve cada IA dentro do grupo e não serve para ordenar uma contra a outra.

**A média do grupo esconde diferenças internas.** Serviços ao consumidor mistura mercados com norma federal própria e outros em que o governo quase não aparece, por isso o percentual do grupo não vale para cada serviço dentro dele.

## A intenção da pergunta muda a fonte?

**Perguntas informacionais trouxeram mais governo do que perguntas que pedem o nome de uma empresa, nas três IAs.** A comparação usa só conjuntos com ao menos 10 perguntas de cada tipo.

| IA | Conjuntos | Governo quando pede nome | Governo na informacional |
| --- | --- | --- | --- |
| ChatGPT | 4 | 27,8% | 57,8% |
| Gemini | 3 | 14,3% | 40,7% |
| Perplexity | 4 | 26,8% | 67,0% |

Os conjuntos variam de uma IA para outra, então a tabela se lê na linha, nunca na coluna. No Gemini, o vídeo também cresceu na informacional, de 11,8% para 37,0%.

## O resultado da API vale para a tela do ChatGPT?

**A API e a tela do ChatGPT podem citar tipos de fonte bem diferentes, e este estudo mediu só a API.** No [estudo sobre saúde mental](https://arxiv.org/abs/2609.00319) descrito a seguir, governo e órgãos públicos foram 70,6% das citações do modelo da OpenAI pela API e 26,4% das citações do ChatGPT gratuito, com outro modelo e outro tema.

Para quem mede visibilidade, a consequência é registrar o canal em cada linha e nunca somar os dois, como detalho no [protocolo de medição com versão](https://lucasferraz.com/blog/protocolo-de-medicao-com-versao/).

## O que outros estudos já mediram?

**A comparação de tipos de fonte entre IAs não começou aqui.** Dois artigos anteriores ajudam a ler estes números.

- **Saúde mental, agosto de 2026:** uma auditoria com perguntas em inglês e parte delas em outros seis idiomas, no ChatGPT, no AI Overview do Google e no Perplexity. Cada um favoreceu um tipo, com governo e órgãos públicos à frente no ChatGPT (26,4% das citações), fonte acadêmica no Perplexity (24,3%) e saúde comercial no AI Overview (25,7%). Os dados são abertos;
- **[Marcas e produtos, setembro de 2025](https://arxiv.org/abs/2509.08919):** uma comparação entre site de marca, mídia editorial e rede social. Em perguntas sobre marcas conhecidas, a mídia editorial foi 93,5% das fontes do ChatGPT e 63,4% das do Gemini.

Os percentuais deles contam citações, e os daqui contam presença por pergunta, então os números não se comparam direto. **Nos estudos que consultei, não encontrei essa comparação em português do Brasil com intervalo de 95% e dados abertos.** É o espaço que este levantamento ocupa, com os limites descritos no fim da página.

## Como este estudo se liga ao anterior?

O artigo [Tipos de fonte nas respostas de IA a pequenas empresas no Brasil](https://lucasferraz.com/estudos/tipos-de-fonte-nas-respostas-de-ia/) contou governo em 2,1% das respostas com fonte, em perguntas sobre site, SEO e contratação de marketing. O recorte por profissão daquele levantamento está no [relatório da agência](https://lucasferrazseo.com/blog/benchmark/fontes-que-as-ias-citam/). Aqui as perguntas são de outros mercados, a unidade de contagem é a pergunta e a lista de classificação cresceu.

**Os percentuais dos dois estudos não se comparam ponto a ponto.** Em conjunto, eles sugerem que uma média geral de fontes diz pouco sobre um mercado específico.

## Método

- **Desenho:** Estudo descritivo que faz a mesma pergunta às três IAs e compara o tipo de fonte citado. São 6.368 respostas a 837 perguntas de mercado, 6.325 delas com fonte, com 26.281 citações de domínio.
- **Coleta:** API com busca na web disponível, sem forçar a busca, com um texto fixo de neutralização contra personalização.
- **Modelos:** gpt-6-luna, gemini-3.8-flash e perplexity/sonar.
- **Janela:** 15 de outubro a 26 de dezembro de 2026.
- **Unidade:** A pergunta. Repetições da mesma pergunta viram uma fração, e cada pergunta vale um.
- **Comparação entre IAs:** 442 perguntas respondidas com fonte pelas três, das quais 426 estão nos seis conjuntos com 15 perguntas ou mais. Cada conjunto tem o mesmo peso.
- **Intervalo de 95%:** 1.000 reamostragens das perguntas dentro de cada conjunto.
- **Sites em comum:** Uma resposta contra uma resposta, em todas as combinações de rodada da mesma pergunta. A comparação da IA com ela mesma usa só perguntas com duas respostas com fonte ou mais, 426 no ChatGPT, 425 no Gemini e 416 no Perplexity.
- **Classificação:** Cada domínio entra em um tipo por lista revisada e por padrão de endereço. Reli um a um os domínios com três citações ou mais que estavam em site de empresa, tipo que também recebe site privado sem outra categoria, como blog e página religiosa.
- **Anonimização:** Os dados abertos trazem só grupo amplo e contagem, sem pergunta, domínio, cidade ou nome de empresa, e nenhum grupo sai com um conjunto só.
- **Versão:** Protocolo de contagem 2.0, de 27 de dezembro de 2026.

## Limitações

- As perguntas foram escolhidas para medir páginas específicas de projetos em que trabalho. Os percentuais não valem para o Brasil inteiro nem para todo o mercado do grupo.
- A anonimização junta mercados diferentes em grupos largos, e parte do detalhe se perde.
- Em uma amostra de 200 citações contadas como site de empresa, 8 (4%) cabiam em outro tipo e outras 5 eram duvidosas, em uma única leitura.
- Os sites medidos nos próprios projetos saíram da contagem, o que reduz a presença de site de empresa.
- O Claude ficou fora porque a coleta dele não registrou quais fontes foram citadas no texto, só as consultadas.
- O resultado descreve a API, e a diferença para a interface pode ser grande no ChatGPT.
- O desenho não explica por que a IA escolheu a fonte nem indica que mudar o site altere a citação.

## Posição do autor

Antes de escolher onde investir em citação, eu olho o tipo de fonte que cada IA já usa naquele mercado. Quando o governo ocupa a resposta, eu trato a página da empresa como complemento da norma e cito a norma nela. É hipótese de trabalho, o estudo não mostra causa.

## Perguntas frequentes

### Por que ChatGPT, Gemini e Perplexity citam fontes diferentes?

O estudo mede a diferença entre ChatGPT, Gemini e Perplexity, mas não prova a causa. Cada assistente busca na web por um caminho próprio e exibe uma quantidade própria de fontes. Pela documentação da API, o Gemini se apoia na Busca do Google. Nas 426 perguntas comparadas, ele citou governo em 11,2% das respostas, contra 43,7% no ChatGPT.

### Quais fontes o ChatGPT usa em perguntas de mercado?

O ChatGPT citou site de empresa em 74,8% das respostas às 426 perguntas de mercado comparadas neste estudo, de outubro a dezembro de 2026. Governo veio em seguida, com 43,7%, e diretório ou marketplace apareceu em 30,9%. Imprensa ficou em 4,7% e vídeo, em 0,5%. Os números valem para a API com busca na web.

### Qual fonte o Gemini usa mais?

O Gemini citou site de empresa em 92,7% das respostas às mesmas 426 perguntas, a maior presença entre as três IAs. Diretório ou marketplace apareceu em 39,6%, imprensa em 25,1% e vídeo em 11,7%. Ele também exibiu mais domínios por resposta, o que aumenta a chance de qualquer tipo de fonte aparecer na lista.

### ChatGPT, Gemini e Perplexity citam os mesmos sites?

ChatGPT, Gemini e Perplexity citam poucos sites em comum. Nas mesmas 426 perguntas, os sites repetidos somaram 9,4% do total entre ChatGPT e Gemini e 19,6% entre ChatGPT e Perplexity. Nas três juntas, foram 3,3%. A lista também muda quando a pergunta se repete na mesma IA, então uma resposta isolada diz pouco.

### Vale otimizar para uma IA só?

O estudo não testa otimização, então não responde se vale priorizar uma IA. Ele mostra que o resultado medido em uma não descreve as outras. Vídeo apareceu em 11,7% das respostas do Gemini e em nenhuma do Perplexity nas mesmas perguntas. Por isso, eu meço cada IA em separado antes de decidir onde trabalhar.

### Posso usar os dados deste estudo em pesquisa ou reportagem?

Os dados deste estudo podem ser usados em pesquisa, aula ou reportagem, com crédito a Lucas Ferraz e link para a página, nos termos da licença aberta CC BY 4.0. As planilhas trazem percentuais por tipo de fonte, IA e grupo amplo de mercado. Perguntas, domínios citados e nomes de empresas ficam fora para preservar quem foi medido.

## Como citar

FERRAZ, Lucas. Fontes citadas por ChatGPT, Gemini e Perplexity na mesma pergunta: tipos de fonte em perguntas de mercado no Brasil (out. a dez. de 2026). Zenodo, 2026. Conjunto de dados. DOI 10.5281/zenodo.25692629.

Ferraz, L. (2026). Fontes citadas por ChatGPT, Gemini e Perplexity na mesma pergunta: tipos de fonte em perguntas de mercado no Brasil (out. a dez. de 2026) (Versão 1.0) [Conjunto de dados]. Zenodo. https://doi.org/10.5281/zenodo.25692629

## Referências

- Sources of Truth. A Multi-Platform, Multilingual Audit of Citations in AI Mental Health Information Queries (arXiv 2609.00319). https://arxiv.org/abs/2609.00319
- Generative Engine Optimization. How to Dominate AI Search (arXiv 2509.08919). https://arxiv.org/abs/2509.08919
- Google AI for Developers. Grounding with Google Search. https://ai.google.dev/gemini-api/docs/google-search
- Ferraz, L. Fontes que as IAs citam, dados e protocolo 1.0. Zenodo (DOI 10.5281/zenodo.24620181). https://doi.org/10.5281/zenodo.24620181

## Fonte e licença

Fonte oficial e canônica: https://lucasferraz.com/estudos/fontes-citadas-por-chatgpt-gemini-e-perplexity/\
Autor: Lucas Ferraz.\
Licença: Creative Commons Atribuição 4.0 Internacional (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/. Reutilização permitida citando a fonte com link para a URL canônica desta página.
