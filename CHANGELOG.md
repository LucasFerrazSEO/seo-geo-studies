# Changelog

## 1.3.0 (2026-12-27)

New study: sources cited by ChatGPT, Gemini and Perplexity for the same question (10.5281/zenodo.25692629), with full text, aggregated data and method. The links point to the Zenodo version that includes the article in PDF (record 25693725, same data).

The study table now shows the main finding of each study, with the most recent first, and the README opens with a chart drawn from the data by `scripts/build_charts.py`. Each study README in English has a key findings section. `scripts/check_repo.py` and a GitHub Actions workflow check checksums, links and charts on every push, and the Zenodo comparison runs once a month. `verify_zenodo.py` retries when Zenodo is slow. The version in `CITATION.cff`, which had stayed at 1.0.0, now follows this changelog. No data file of an earlier study changed.

## 1.2.5 (2026-11-29)

Zenodo DOIs for two studies: law firms recommended by AI (10.5281/zenodo.24641011) and AI visibility benchmark for local services (10.5281/zenodo.24641101), with the deposited READMEs and dictionaries. The FAQ entry about studies without a DOI was replaced, since every study now has one. No figure or CSV data file changed.

## 1.2.4 (2026-11-29)

Law firms study: the author quote in the Portuguese text now says client questions, in the plural, as in the method (two question types). No figure, data file or record changed.

## 1.2.3 (2026-11-28)

Count correction in the law firms study: two cited names are the same firm. Firms went from 25 to 24, firms in two surfaces from 4 to 5; the 29 citations did not change. The AI visibility panel was regenerated; only the law firm rows of part B changed. The two individual professionals are coded in the law firms data. The method text now states the logged-in surfaces and the two question types, and the panel text states what is outside the open files. The files of the first editions were replaced.

## 1.2.2 (2026-11-28)

Zenodo DOI for the AI readiness of GEO agencies study (10.5281/zenodo.24639675), with the deposited README and the full variable dictionary. The study text now states that the llms.txt percentages use all 19 agencies as the base, with one site not checked; no figure changed. `verify_zenodo.py` lists local files that are not part of a Zenodo record.

## 1.2.1 (2026-11-28)

Zenodo DOIs for two studies: what blocks service business websites (10.5281/zenodo.24638358) and Google reputation of local businesses (10.5281/zenodo.24638360). The data files match the Zenodo records.

## 1.2.0 (2026-11-28)

Four-case study: full text and data of version 3.1 (Zenodo record 24636977), with recalculated figures and revised company profiles. Query-level and page-level files were replaced by totals by intent and by page type.

## 1.1.0 (2026-11-28)

Four-case study: full text of version 3.0 and data without brands (segment, ICP, services or products and region served).

## 1.0.1 (2026-11-28)

AI Mode study: added the method, results and limitations sections of the published page.

## 1.0.0 (2026-11-28)

First public version: seven studies with full text and data, and one study listed as a record with its DOI.
