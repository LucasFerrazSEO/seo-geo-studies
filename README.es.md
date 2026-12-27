[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# seo-geo-studies

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)

Estudios de SEO y GEO publicados por Lucas Ferraz: texto completo, datos en CSV, diccionarios de variables, protocolos y enlace al DOI en Zenodo cuando existe.

Creado y mantenido por Lucas Ferraz, especialista en SEO y Generative Engine Optimization en Brasil, bajo la licencia CC BY 4.0. Para citarlo, usa **Cite this repository** en GitHub (`CITATION.cff`).

![Presencia de gobierno, directorios, prensa y video en las respuestas, por IA](assets/sources-same-question.es.svg)

Del estudio más reciente: [Fuentes citadas por ChatGPT, Gemini y Perplexity ante la misma pregunta](studies/2026-12-sources-same-question/README.es.md).

## De un vistazo

| | |
|---|---|
| Qué es | Colección abierta de estudios de SEO y GEO con datos |
| Para quién es | Profesionales de SEO y GEO, investigadores, periodistas y analistas de datos que estudian la búsqueda con IA en Brasil |
| Problema que resuelve | Datos abiertos y citables, con protocolo y DOI, sobre cómo la búsqueda y los sistemas de IA citan y recomiendan empresas en Brasil |
| Qué incluye | 9 estudios, texto completo de cada uno, datos en CSV UTF-8, diccionarios de variables, protocolos, DOI en Zenodo, checksums y scripts de verificación |
| Idioma del contenido | Portugués de Brasil (textos completos), README de los estudios en inglés, portugués y español |
| Superficies relacionadas | Google AI Mode, Búsqueda de Google, asistentes de IA |
| Limitaciones | Las muestras no son un censo, las respuestas de IA cambian con el tiempo y ningún estudio afirma causalidad |
| Licencia | Texto y datos CC BY 4.0, scripts MIT |
| Versión | v1.3.0 |
| Autor | Lucas Ferraz |
| Cómo citar | El DOI de cada estudio (Zenodo), o `Cite this repository` (`CITATION.cff`) |

## Contenido

- [De un vistazo](#de-un-vistazo)
- [Estudios](#estudios)
- [Cómo citar](#cómo-citar)
- [Formato de los datos](#formato-de-los-datos)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Más información](#más-información)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Estudios

| Estudio | Hallazgo principal | Fecha | DOI | Enlaces |
|---|---|---|---|---|
| [Fuentes citadas por ChatGPT, Gemini y Perplexity ante la misma pregunta](studies/2026-12-sources-same-question/README.es.md) | Los sitios de gobierno aparecieron en el 43,7% de las respuestas de ChatGPT y el 11,2% de las de Gemini a las mismas preguntas | 2026-12 | [10.5281/zenodo.25692629](https://zenodo.org/records/25693725) | [página](https://lucasferraz.com/estudos/fontes-citadas-por-chatgpt-gemini-e-perplexity/), [datos](studies/2026-12-sources-same-question/data) |
| [Reputación en Google de negocios locales](studies/2026-11-local-business-google-reputation/README.es.md) | Los dueños respondieron al 39,1% de 1.183 reseñas recientes | 2026-11 | [10.5281/zenodo.24638360](https://zenodo.org/records/24638361) | [página](https://lucasferrazseo.com/blog/benchmark/reputacao-no-google-de-negocios-locais/), [datos](studies/2026-11-local-business-google-reputation/data) |
| [Fuentes que citan las IA](studies/2026-11-sources-ai-cites/README.es.md) | El sitio de empresa apareció en el 87,7% de 8.261 respuestas con fuente | 2026-11 | [10.5281/zenodo.24620181](https://zenodo.org/records/24620182) | [página](https://lucasferrazseo.com/blog/benchmark/fontes-que-as-ias-citam/), [datos](studies/2026-11-sources-ai-cites/data) |
| [Benchmark de visibilidad en IA para servicios locales](studies/2026-11-ai-visibility-local-services/README.es.md) | El 96% de 91 respuestas válidas nombró una correduría de seguros, con 5,2 nombres por respuesta | 2026-11 | [10.5281/zenodo.24641101](https://zenodo.org/records/24641102) | [página](https://lucasferrazseo.com/blog/benchmark/benchmark-de-visibilidade-em-ia/), [datos](studies/2026-11-ai-visibility-local-services/data) |
| [Qué frena los sitios de empresas de servicios](studies/2026-11-what-blocks-service-business-websites/README.es.md) | 89 de 142 sitios (62,7%) tenían páginas de servicio sin alcance ni criterios de contratación | 2026-11 | [10.5281/zenodo.24638358](https://zenodo.org/records/24638359) | [página](https://lucasferrazseo.com/blog/benchmark/erros-em-sites-de-empresas/), [datos](studies/2026-11-what-blocks-service-business-websites/data) |
| [Cuándo el AI Mode de Google arma una tabla en la respuesta](studies/2026-10-ai-mode-tables/README.es.md) | AI Mode armó una tabla en 56 de 106 páginas (52,8%) | 2026-10 | [10.5281/zenodo.23130680](https://zenodo.org/records/23130681) | [página](https://lucasferraz.com/estudos/quando-o-ai-mode-monta-tabela/), [datos](studies/2026-10-ai-mode-tables/data) |
| [Despachos de abogados recomendados por la IA en Brasil](studies/2026-09-law-firms-recommended-by-ai/README.es.md) | Cinco superficies de IA citaron 24 despachos, y solo 5 aparecieron en más de una | 2026-09 | [10.5281/zenodo.24641011](https://zenodo.org/records/24641012) | [página](https://lucasferrazseo.com/blog/benchmark/benchmark-de-escritorios-de-advocacia-recomendados-pela-ia/), [datos](studies/2026-09-law-firms-recommended-by-ai/data) |
| [Preparación para IA de las agencias de GEO en Brasil](studies/2026-09-geo-agencies-ai-readiness/README.es.md) | 8 de 19 agencias mantenían un llms.txt curado con datos reales de la empresa | 2026-09 | [10.5281/zenodo.24639675](https://zenodo.org/records/24639676) | [página](https://lucasferrazseo.com/blog/benchmark/prontidao-ia-agencias-geo/), [datos](studies/2026-09-geo-agencies-ai-readiness/data) |
| [Cómo los sistemas de IA citan sitios de pequeñas empresas brasileñas: un estudio de cuatro casos](studies/2026-08-ai-citation-four-sme-cases/README.es.md) | Las páginas informativas concentraron del 74% al 94% de las impresiones de IA de Google en los cuatro sitios | 2026-08 | [10.5281/zenodo.22004745](https://zenodo.org/records/24636977) | [página](https://lucasferraz.com/estudos/como-sistemas-de-ia-citam-sites-de-pequenas-empresas-brasileiras/), [datos](studies/2026-08-ai-citation-four-sme-cases/data) |

## Cómo citar

Cite el estudio individual. Use el DOI cuando exista; sin DOI, cite la página del estudio. Cada carpeta tiene un `CITATION.cff`.

## Formato de los datos

Los CSV están en UTF-8. Cada carpeta con datos tiene diccionario de variables y `checksums.sha256`. `python scripts/verify_zenodo.py` compara los archivos que tienen registro en Zenodo con el MD5 publicado allí.

## Preguntas frecuentes

**¿Todos los estudios tienen DOI?** Sí. Todos los estudios de la tabla tienen registro en Zenodo.

## Limitaciones

Cada estudio declara sus propios límites. Las muestras no son un censo, las respuestas de IA cambian con el tiempo y ningún estudio afirma causalidad.

## Más información

Esta página está en portugués de Brasil.

- [Protocolo de medição com versão](https://lucasferraz.com/blog/protocolo-de-medicao-com-versao/)

## Repositorios relacionados

- [ai-recommendation-benchmark-brazil](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil): la misma medición en un formato único, por segmento y fecha, sin nombres de empresas
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol)
- [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger)
- [ai-referrer-report](https://github.com/LucasFerrazSEO/ai-referrer-report)
- [serp-dominant-type](https://github.com/LucasFerrazSEO/serp-dominant-type)
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists)
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization)

## Cómo contribuir

Informe errores en [GitHub Issues](https://github.com/LucasFerrazSEO/seo-geo-studies/issues). Vea la [guía de contribución](CONTRIBUTING.md), en inglés.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, creación de sitios y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

Texto y datos: CC BY 4.0 ([LICENSE](LICENSE)). Scripts: MIT ([scripts/LICENSE](scripts/LICENSE)).
