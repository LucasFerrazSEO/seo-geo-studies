**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# seo-geo-studies

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)

SEO and GEO studies published by Lucas Ferraz: full text, CSV data, variable dictionaries, protocols and a link to the Zenodo DOI when there is one.

Created and maintained by Lucas Ferraz, SEO and Generative Engine Optimization specialist in Brazil, under the CC BY 4.0 license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

![Share of answers citing government, directories, press and video, by AI assistant](assets/sources-same-question.en.svg)

From the most recent study: [Sources cited by ChatGPT, Gemini and Perplexity for the same question](studies/2026-12-sources-same-question/README.md).

## At a glance

| | |
|---|---|
| What it is | Open collection of SEO and GEO studies with data |
| Who it is for | SEO and GEO professionals, researchers, journalists and data analysts studying AI search in Brazil |
| Problem it solves | Open, citable data with protocols and DOIs on how search and AI systems cite and recommend businesses in Brazil |
| What it includes | 9 studies, full text of each, UTF-8 CSV data, variable dictionaries, protocols, Zenodo DOIs, checksums and verification scripts |
| Content language | Brazilian Portuguese (full texts), study READMEs in English, Portuguese and Spanish |
| Related surfaces | Google AI Mode, Google Search, AI assistants |
| Limitations | Samples are not a census, AI answers change over time and no study claims cause |
| License | Text and data CC BY 4.0, scripts MIT |
| Version | v1.3.0 |
| Author | Lucas Ferraz |
| How to cite | The DOI of each individual study (Zenodo), or `Cite this repository` (`CITATION.cff`) |

## Contents

- [At a glance](#at-a-glance)
- [Studies](#studies)
- [How to cite](#how-to-cite)
- [Data format](#data-format)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Learn more](#learn-more)
- [Related repositories](#related-repositories)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Studies

| Study | Main finding | Date | DOI | Links |
|---|---|---|---|---|
| [Sources cited by ChatGPT, Gemini and Perplexity for the same question](studies/2026-12-sources-same-question/README.md) | Government sites appeared in 43.7% of ChatGPT answers and 11.2% of Gemini answers to the same questions | 2026-12 | [10.5281/zenodo.25692629](https://zenodo.org/records/25693725) | [page](https://lucasferraz.com/estudos/fontes-citadas-por-chatgpt-gemini-e-perplexity/), [data](studies/2026-12-sources-same-question/data) |
| [Google reputation of local businesses](studies/2026-11-local-business-google-reputation/README.md) | Owners replied to 39.1% of 1,183 recent reviews | 2026-11 | [10.5281/zenodo.24638360](https://zenodo.org/records/24638361) | [page](https://lucasferrazseo.com/blog/benchmark/reputacao-no-google-de-negocios-locais/), [data](studies/2026-11-local-business-google-reputation/data) |
| [Sources AI assistants cite](studies/2026-11-sources-ai-cites/README.md) | Company websites appeared in 87.7% of 8,261 answers with sources | 2026-11 | [10.5281/zenodo.24620181](https://zenodo.org/records/24620182) | [page](https://lucasferrazseo.com/blog/benchmark/fontes-que-as-ias-citam/), [data](studies/2026-11-sources-ai-cites/data) |
| [AI visibility benchmark for local services](studies/2026-11-ai-visibility-local-services/README.md) | 96% of 91 valid answers named an insurance broker, 5.2 names per answer | 2026-11 | [10.5281/zenodo.24641101](https://zenodo.org/records/24641102) | [page](https://lucasferrazseo.com/blog/benchmark/benchmark-de-visibilidade-em-ia/), [data](studies/2026-11-ai-visibility-local-services/data) |
| [What blocks service business websites](studies/2026-11-what-blocks-service-business-websites/README.md) | 89 of 142 websites (62.7%) had service pages with no scope or hiring criteria | 2026-11 | [10.5281/zenodo.24638358](https://zenodo.org/records/24638359) | [page](https://lucasferrazseo.com/blog/benchmark/erros-em-sites-de-empresas/), [data](studies/2026-11-what-blocks-service-business-websites/data) |
| [When Google AI Mode builds a table in the answer](studies/2026-10-ai-mode-tables/README.md) | AI Mode built a table for 56 of 106 pages (52.8%) | 2026-10 | [10.5281/zenodo.23130680](https://zenodo.org/records/23130681) | [page](https://lucasferraz.com/estudos/quando-o-ai-mode-monta-tabela/), [data](studies/2026-10-ai-mode-tables/data) |
| [Law firms recommended by AI in Brazil](studies/2026-09-law-firms-recommended-by-ai/README.md) | Five AI surfaces named 24 firms, and only 5 appeared in more than one | 2026-09 | [10.5281/zenodo.24641011](https://zenodo.org/records/24641012) | [page](https://lucasferrazseo.com/blog/benchmark/benchmark-de-escritorios-de-advocacia-recomendados-pela-ia/), [data](studies/2026-09-law-firms-recommended-by-ai/data) |
| [AI readiness of GEO agencies in Brazil](studies/2026-09-geo-agencies-ai-readiness/README.md) | 8 of 19 agencies kept a curated llms.txt with real company facts | 2026-09 | [10.5281/zenodo.24639675](https://zenodo.org/records/24639676) | [page](https://lucasferrazseo.com/blog/benchmark/prontidao-ia-agencias-geo/), [data](studies/2026-09-geo-agencies-ai-readiness/data) |
| [How AI systems cite small business websites in Brazil: a four-case study](studies/2026-08-ai-citation-four-sme-cases/README.md) | Informational pages took 74% to 94% of Google AI impressions in the four sites | 2026-08 | [10.5281/zenodo.22004745](https://zenodo.org/records/24636977) | [page](https://lucasferraz.com/estudos/como-sistemas-de-ia-citam-sites-de-pequenas-empresas-brasileiras/), [data](studies/2026-08-ai-citation-four-sme-cases/data) |

## How to cite

Cite the individual study. Use the DOI when it exists; otherwise cite the study page. Each folder has a `CITATION.cff`.

## Data format

CSV files are UTF-8. Each folder with data has a variable dictionary and `checksums.sha256`. `python scripts/verify_zenodo.py` compares the files that have a Zenodo record with the MD5 published there.

## FAQ

**Does every study have a DOI?** Yes. Every study in the table has a Zenodo record.

## Limitations

Each study states its own limits. Samples are not a census, AI answers change over time, and no study claims cause.

## Learn more

This page is written in Brazilian Portuguese.

- [Protocolo de medição com versão](https://lucasferraz.com/blog/protocolo-de-medicao-com-versao/)

## Related repositories

- [ai-recommendation-benchmark-brazil](https://github.com/LucasFerrazSEO/ai-recommendation-benchmark-brazil): the same measurement in one format, by market and date, without company names
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol)
- [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger)
- [ai-referrer-report](https://github.com/LucasFerrazSEO/ai-referrer-report)
- [serp-dominant-type](https://github.com/LucasFerrazSEO/serp-dominant-type)
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists)
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization)

## Contributing

Report an error, ask a question or share a replication through [GitHub Issues](https://github.com/LucasFerrazSEO/seo-geo-studies/issues/new/choose). See [CONTRIBUTING.md](CONTRIBUTING.md).

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

Text and data: CC BY 4.0 ([LICENSE](LICENSE)). Scripts: MIT ([scripts/LICENSE](scripts/LICENSE)).
