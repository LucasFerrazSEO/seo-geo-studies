# Fontes que as IAs citam: tipos de fonte em 8.261 respostas de IA a perguntas de pequenas empresas no Brasil (set. a nov. de 2026)

**Autor:** Lucas Ferraz (Lucas Ferraz SEO, Belo Horizonte, Brasil) · ORCID 0009-0004-1265-7226
**Estudo relacionado:** complementa "Como sistemas de IA citam sites de pequenas empresas brasileiras" (DOI 10.5281/zenodo.22004745, registro https://zenodo.org/records/22928424), que leu relatórios de plataforma (Google Search Console e Bing Webmaster Tools) de quatro sites; este lê as fontes que as próprias IAs mostram nas respostas e tem DOI próprio.
**Protocolo de contagem:** 1.0 (2026-11-28) · **Licença:** CC BY 4.0 · **Página do estudo:** https://lucasferrazseo.com/blog/benchmark/fontes-que-as-ias-citam/

## Pergunta

Quando uma pequena empresa no Brasil pergunta a uma IA sobre marketing, site, SEO ou contratação desses serviços, que tipos de fonte aparecem citados na resposta?

## Origem do dado

Registro de rodadas de citação da Lucas Ferraz SEO (`rodadas.json`), em que cada linha é uma resposta de uma IA a uma pergunta fixa, com a lista das fontes que a resposta mostrou (campo `fontes_topo`). As perguntas são as que donos de pequenas empresas fazem sobre o mercado da agência: contratação por cidade, por segmento profissional (advogados, contadores, médicos, nutricionistas etc.), conceitos (o que é GEO, quanto tempo leva um site) e ferramentas. Cada pergunta é feita 3 vezes por IA (rodada do site: 12 consultas por pergunta nas 4 IAs principais), com conversa nova e um bloco fixo de neutralização contra memória e personalização.

## O que conta como resposta válida

- linha no formato com `superficie`, `canal` e `data` (as 60 linhas do formato antigo, de agosto e setembro de 2026, não guardam fontes e ficam fora);
- `status` = `valida`, ou `status` ausente nas linhas anteriores à criação desse campo (recusa e resposta não obtida ficam fora: 225 linhas);
- lista de fontes registrada, mesmo vazia (261 linhas sem a lista ficam fora; 85 sem superfície e 12 sem data também);
- data até 2026-11-27.

Duplicatas exatas (mesma data, superfície, pergunta, rodada, canal e lista de fontes) contam uma vez: 625 removidas. Resultado: **10.543 respostas válidas**, em 58 dias de medição, de 2026-09-23 a 2026-11-27, com 1.081 perguntas distintas. **8.261 respostas (78,4%) mostraram ao menos um domínio como fonte**, num total de 37.011 citações de domínio (domínio contado uma vez por resposta) e 6.271 domínios distintos. Itens da lista que não são domínio (nome de marca lido na tela, 2.324 ocorrências) ficam fora da contagem por tipo.

## Tipos de fonte

| Tipo (`tipo_fonte`) | O que entra |
|---|---|
| `site_de_empresa` | site de empresa, inclusive o blog dela (agências, softwares, hospedagens, consultorias) |
| `diretorio_marketplace` | diretório, marketplace e plataforma de avaliação de fornecedores (ex.: oHub, Clutch, Sortlist, GetNinjas, diretório de agências da Semrush) |
| `lista_ranking_terceiro` | site cujo domínio é de lista ou ranking de empresas |
| `imprensa` | veículo de notícias e imprensa do setor |
| `rede_social_forum` | rede social, fórum e comunidade (LinkedIn, Reddit, Medium, GitHub) |
| `video` | YouTube, Vimeo, TikTok |
| `wikipedia` | Wikipédia e projetos irmãos |
| `governo` | domínios .gov, .gov.br, .jus.br, .leg.br, .mp.br, .mil.br, europa.eu |
| `documentacao_oficial` | documentação e central de ajuda de buscador, IA ou padrão web (Google Search Central, Central de Ajuda do Google, OpenAI, Anthropic, Microsoft Learn, MDN, W3C, schema.org) |
| `entidade_conselho` | conselhos profissionais (CFM, CFP, CFN, CFO, OAB e afins), Sebrae, Registro.br |
| `academia_pesquisa` | arXiv, SciELO, domínios .edu e de universidades |
| `proprio_autor` | lucasferrazseo.com e lucasferraz.com |

Classificação por domínio, em três camadas (arquivo `classificacao.csv`): (1) lista revisada à mão; (2) regras por padrão de domínio; (3) o restante vira `site_de_empresa`. Todos os 491 domínios com 13 citações ou mais foram lidos à mão. Peso de cada camada nas 37.011 citações: lista revisada 59,4%, regras 2,3%, padrão sem revisão 38,3%.

## Resultado geral

Percentual das 8.261 respostas com fonte que citaram ao menos um domínio do tipo, e participação do tipo nas 37.011 citações:

| Tipo | % das respostas | % das citações |
|---|---|---|
| Site de empresa | 87,7 | 79,6 |
| Documentação oficial | 24,7 | 7,9 |
| Site do autor do estudo | 11,9 | 2,7 |
| Imprensa | 10,7 | 3,1 |
| Diretório e marketplace | 8,9 | 2,5 |
| Rede social, fórum e comunidade | 4,5 | 1,1 |
| Entidade e conselho | 3,2 | 0,8 |
| Academia e pesquisa | 2,3 | 0,7 |
| Wikipédia | 2,1 | 0,5 |
| Governo | 2,1 | 0,6 |
| Lista ou ranking de terceiro | 1,9 | 0,4 |
| Vídeo | 1,1 | 0,3 |

Recortes por superfície, protocolo, mês, grupo de pergunta e segmento profissional em `agregado.csv`.

## Mudança de protocolo ao longo das rodadas

O número só se compara dentro do mesmo protocolo (coluna `protocolo`):

- **navegador** (`embutido`, `chrome-extensao`): a resposta é lida na interface da IA; a lista de fontes é a que a tela mostra. Usado em todas as IAs até 2026-10-15; no Gemini até 2026-11-06; o app do Gemini (chat temporário) entra como linha própria a partir de 2026-11-06; a IA do Google (AI Mode e AI Overview) só tem 27 respostas, amostra pequena.
- **api** (a partir de 2026-10-15 para ChatGPT, Claude e Perplexity; a partir de 2026-11-06 para o Gemini): a pergunta vai pela API do modelo com busca na web ligada e a lista de fontes é a que a API devolve.

Na API quase toda resposta traz fonte (99,6%); no navegador, 58,2%, porque a interface nem sempre exibe a fonte (no app do Gemini, 23,6%). Por isso o estudo publica os recortes `superficie_protocolo` e não soma protocolos para comparar IAs.

## Limites e o que o estudo não prova

- **Padrão descritivo, nunca causa.** O estudo diz que tipo de fonte aparece; não diz por que a IA escolheu a fonte nem que mudar de tipo de site faz uma empresa ser citada.
- **Perguntas do mercado de uma agência.** São perguntas sobre marketing, sites, SEO e GEO feitas por pequenas empresas, escolhidas para medir as páginas da própria agência. Não representam todas as perguntas que pequenas empresas fazem às IAs (saúde, finanças, jurídico ficam fora).
- **Viés do autor.** As perguntas miram termos em que o site do autor compete; por isso o site do autor aparece (11,9% das respostas com fonte) e é contado à parte. Parte das citações de imprensa pode ser de matérias que mencionam o próprio autor.
- **Classificação por domínio, não por página.** Uma lista de "melhores agências" publicada no blog de uma empresa conta como site de empresa; `lista_ranking_terceiro` só pega o domínio inteiro de ranking, então esse tipo está subestimado. 38,3% das citações vêm de domínios pequenos classificados por padrão, sem leitura individual.
- **Lista de fontes registrada, não a resposta inteira.** No navegador, conta o que a interface exibiu; algumas linhas antigas guardam só as primeiras fontes.
- **Janela curta e IAs em mudança.** 58 dias, com troca de modelo e de protocolo no meio; os modelos da API estão nomeados no campo `canal`.
- **Sem dado de cliente.** Nenhuma linha identifica cliente da agência; o arquivo de respostas não traz domínio.

## Arquivos

- `respostas.csv`: uma linha por resposta válida, com data, superfície, protocolo, canal, rodada, grupo de pergunta, segmento profissional, número de domínios e número de domínios de cada tipo.
- `agregado.csv`: recortes (geral, superfície, protocolo, superfície × protocolo, mês, grupo de pergunta e segmento profissional com 100 respostas ou mais).
- `classificacao.csv`: lista revisada e regras da classificação, com as citações que cada uma cobriu.
- `dicionario.csv`: descrição de cada coluna.
- Script que gera os arquivos: `scripts/estudo-e3-fontes-ia.py` (rodado em 2026-11-28, corte 2026-11-27).
