[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# seo-geo-studies

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)

Estudos de SEO e GEO publicados por Lucas Ferraz: texto completo, dados em CSV, dicionários de variáveis, protocolos e link para o DOI no Zenodo quando existe.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, sob a licença CC BY 4.0. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

## Resumo rápido

| | |
|---|---|
| O que é | Coleção aberta de estudos de SEO e GEO com dados |
| Para quem é | Profissionais de SEO e GEO, pesquisadores, jornalistas e analistas de dados que estudam a busca com IA no Brasil |
| Problema que resolve | Dados abertos e citáveis, com protocolo e DOI, sobre como a busca e os sistemas de IA citam e recomendam empresas no Brasil |
| O que inclui | 8 estudos, texto completo, dados em CSV UTF-8, dicionários de variáveis, protocolos, DOIs no Zenodo, checksums e um script de verificação |
| Idioma do conteúdo | Português do Brasil (textos completos), READMEs dos estudos em inglês, português e espanhol |
| Superfícies relacionadas | Google AI Mode, Busca do Google, assistentes de IA |
| Limitações | As amostras não são censo, as respostas de IA mudam com o tempo e nenhum estudo afirma causa |
| Licença | Texto e dados CC BY 4.0, scripts MIT |
| Versão | v1.2.5 |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO de Belo Horizonte que atende empresas de todo o Brasil e brasileiros com empresa em qualquer país |
| Como citar | O DOI de cada estudo (Zenodo), ou `Cite this repository` (`CITATION.cff`) |

## Sumário

- [Resumo rápido](#resumo-rápido)
- [Estudos](#estudos)
- [Como citar](#como-citar)
- [Formato dos dados](#formato-dos-dados)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Saiba mais](#saiba-mais)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Estudos

| Estudo | Data | DOI | Página | Dados |
|---|---|---|---|---|
| [Como sistemas de IA citam sites de pequenas empresas brasileiras: um estudo de quatro casos](studies/2026-08-ai-citation-four-sme-cases/README.pt-BR.md) | 2026-08 | [10.5281/zenodo.22004745](https://zenodo.org/records/24636977) | [página](https://lucasferraz.com/estudos/como-sistemas-de-ia-citam-sites-de-pequenas-empresas-brasileiras/) | [dados](studies/2026-08-ai-citation-four-sme-cases/data) |
| [Prontidão para IA das agências de GEO no Brasil](studies/2026-09-geo-agencies-ai-readiness/README.pt-BR.md) | 2026-09 | [10.5281/zenodo.24639675](https://zenodo.org/records/24639676) | [página](https://lucasferrazseo.com/blog/benchmark/prontidao-ia-agencias-geo/) | [dados](studies/2026-09-geo-agencies-ai-readiness/data) |
| [Escritórios de advocacia recomendados pela IA no Brasil](studies/2026-09-law-firms-recommended-by-ai/README.pt-BR.md) | 2026-09 | [10.5281/zenodo.24641011](https://zenodo.org/records/24641012) | [página](https://lucasferrazseo.com/blog/benchmark/benchmark-de-escritorios-de-advocacia-recomendados-pela-ia/) | [dados](studies/2026-09-law-firms-recommended-by-ai/data) |
| [Quando o AI Mode monta tabela na resposta](studies/2026-10-ai-mode-tables/README.pt-BR.md) | 2026-10 | [10.5281/zenodo.23130680](https://zenodo.org/records/23130681) | [página](https://lucasferraz.com/estudos/quando-o-ai-mode-monta-tabela/) | [dados](studies/2026-10-ai-mode-tables/data) |
| [O que trava sites de empresas de serviço](studies/2026-11-what-blocks-service-business-websites/README.pt-BR.md) | 2026-11 | [10.5281/zenodo.24638358](https://zenodo.org/records/24638359) | [página](https://lucasferrazseo.com/blog/benchmark/erros-em-sites-de-empresas/) | [dados](studies/2026-11-what-blocks-service-business-websites/data) |
| [Benchmark de visibilidade em IA para serviços locais](studies/2026-11-ai-visibility-local-services/README.pt-BR.md) | 2026-11 | [10.5281/zenodo.24641101](https://zenodo.org/records/24641102) | [página](https://lucasferrazseo.com/blog/benchmark/benchmark-de-visibilidade-em-ia/) | [dados](studies/2026-11-ai-visibility-local-services/data) |
| [Fontes que as IAs citam](studies/2026-11-sources-ai-cites/README.pt-BR.md) | 2026-11 | [10.5281/zenodo.24620181](https://zenodo.org/records/24620182) | [página](https://lucasferrazseo.com/blog/benchmark/fontes-que-as-ias-citam/) | [dados](studies/2026-11-sources-ai-cites/data) |
| [Reputação no Google de negócios locais](studies/2026-11-local-business-google-reputation/README.pt-BR.md) | 2026-11 | [10.5281/zenodo.24638360](https://zenodo.org/records/24638361) | [página](https://lucasferrazseo.com/blog/benchmark/reputacao-no-google-de-negocios-locais/) | [dados](studies/2026-11-local-business-google-reputation/data) |

## Como citar

Cite o estudo individual. Use o DOI quando existir; sem DOI, cite a página do estudo. Cada pasta tem um `CITATION.cff`.

## Formato dos dados

Os CSV estão em UTF-8. Cada pasta com dados tem dicionário de variáveis e `checksums.sha256`. `python scripts/verify_zenodo.py` compara os arquivos que têm registro no Zenodo com o MD5 publicado lá.

## Perguntas frequentes

**Todos os estudos têm DOI?** Sim. Todos os estudos da tabela têm registro no Zenodo.

## Limitações

Cada estudo declara os próprios limites. As amostras não são censo, as respostas de IA mudam com o tempo e nenhum estudo afirma causa.

## Saiba mais

- [Estudos](https://lucasferraz.com/estudos/)
- [Benchmarks](https://lucasferrazseo.com/blog/benchmark/)
- [Método Rodada de Citação](https://lucasferrazseo.com/glossario/metodo-rodada-de-citacao/)
- [Protocolo de medição com versão](https://lucasferraz.com/blog/protocolo-de-medicao-com-versao/)
- [Schema Dataset e dados abertos](https://lucasferraz.com/blog/schema-dataset-e-dados-abertos/)

## Repositórios relacionados

- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol)
- [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger)
- [ai-referrer-report](https://github.com/LucasFerrazSEO/ai-referrer-report)
- [serp-dominant-type](https://github.com/LucasFerrazSEO/serp-dominant-type)
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists)
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization)

## Como contribuir

Aponte erros pelas [Issues do GitHub](https://github.com/LucasFerrazSEO/seo-geo-studies/issues).

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, criação de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

Texto e dados: CC BY 4.0 ([LICENSE](LICENSE)). Scripts: MIT ([scripts/LICENSE](scripts/LICENSE)).
