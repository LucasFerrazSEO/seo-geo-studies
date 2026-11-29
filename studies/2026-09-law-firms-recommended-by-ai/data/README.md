# Escritórios de advocacia recomendados pela IA no Brasil: 29 citações em cinco superfícies (21 de setembro de 2026)

**Autor:** Lucas Ferraz (Lucas Ferraz SEO, Belo Horizonte, Brasil) · ORCID 0009-0004-1265-7226
**Versão do dataset:** 2026-11-28 (coleta de 2026-09-21, contagem corrigida em 2026-11-28) · **Protocolo:** o da coleta de 2026-09-21, descrito neste README (não há número de protocolo separado)
**Licença:** CC BY 4.0 · **Idioma:** português do Brasil
**Cobertura:** 2026-09-21, uma sessão · **Página do estudo:** https://lucasferrazseo.com/blog/benchmark/benchmark-de-escritorios-de-advocacia-recomendados-pela-ia/

## Pergunta

Quais escritórios de advocacia cinco IAs citam quando um cliente pede, em português, uma indicação de advogado trabalhista, criminal ou de família no Brasil.

## Amostra e método

Uma pergunta por superfície, uma execução cada, em conversa nova, em 2026-09-21: Perplexity, Gemini, ChatGPT, Google AI Mode e Claude. A codificação foi manual, uma linha por escritório citado.

| Superfície | Tipo de pergunta no CSV | Conta logada no CSV | Citações | Escritórios |
|---|---|---|---|---|
| Perplexity | trabalhista | não | 5 | 5 |
| Gemini | trabalhista, criminal e família | não | 9 | 9 |
| ChatGPT | trabalhista, criminal e família | sim | 3 | 3 |
| Google AI Mode | trabalhista | sim | 5 | 5 |
| Claude | trabalhista, criminal e família | sim | 7 | 7 |

O CSV de rodadas tem 30 registros: 29 citações e uma linha sem escritório (Claude, família), que registra a ausência de indicação. As perguntas publicadas no estudo estão na página. A busca orgânica do Google usada como controle no texto do estudo não está nos arquivos.

## Resultados

Os arquivos trazem 24 escritórios em 29 citações. Cinco aparecem em duas superfícies e nenhum em três. Por área no agregado: 14 trabalhista, 6 criminal, 3 família e 1 multidisciplinar.

| Perfil atribuído | Escritórios |
|---|---|
| corporativo-grande | 7 |
| boutique-penal | 6 |
| boutique-digital | 4 |
| boutique-familia | 3 |
| profissional-individual | 2 |
| boutique-trabalhista | 1 |
| escritorio-local-bh | 1 |

## Correção de 2026-11-28

A primeira edição pública (2026-09-21) contava separados dois nomes da área criminal, um citado pelo Gemini e outro pelo Claude, que são o mesmo escritório. A identidade foi conferida no site oficial do escritório, cuja página de equipe e página institucional trazem os três sobrenomes do segundo nome. Nesta edição o nome foi unificado e o nome do escritório como a IA citou está em `nome_original` (rodadas) e `nomes_originais` (agregado). Efeito: de 25 para 24 escritórios, de quatro para cinco em duas superfícies, de 7 para 6 no perfil boutique-penal e na área criminal. As 29 citações e a contagem por superfície não mudam.

## Nomes no conjunto

Os escritórios aparecem pelo nome, como as IAs responderam. Os dois profissionais individuais aparecem por código (Profissional individual 1 e 2), por serem pessoas físicas; a chave não é publicada. **Citação não é recomendação nem avaliação do autor.** As descrições em `como_descrito` resumem o que a IA afirmou; o autor não conferiu cada afirmação. O estudo não inclui contato, endereço nem site dos citados.

## Limitações

- **Uma execução por superfície.** A resposta de uma IA muda de uma consulta para outra; nada aqui é frequência nem posição estável.
- **Perguntas diferentes.** Perplexity e Google AI Mode têm pergunta só trabalhista no CSV; as outras três, pergunta de três áreas. As superfícies não são comparáveis linha a linha.
- **Conta e localização.** Três das cinco superfícies rodaram em conta logada, e o ChatGPT devolveu nomes de uma só capital para uma pergunta nacional.
- **Existência.** A coleta original não conferiu se cada citado existe. Na conferência de 2026-11-23, um dos 24 escritórios não teve site oficial localizado.
- **URL não verificada** em quatro registros (`presenca_url` = nao_verificado).
- **Perfil sem livro de códigos.** A classificação foi feita por uma pessoa, sem segunda codificação.
- **Descrição, nunca causa.** O conjunto não mostra por que um escritório foi citado.

## Arquivos

- `benchmark-advogados-parte-b-rodadas-2026-09-21-ed2026-11-28.csv`: 30 registros, UTF-8, separador vírgula.
- `benchmark-advogados-parte-b-agregado-2026-09-21-ed2026-11-28.csv`: 24 escritórios, calculado a partir das rodadas.
- `dicionario.csv`: descrição das colunas dos dois arquivos.
- `README.md`: este arquivo.

## Como citar

Ferraz, L. (2026). *Escritórios de advocacia recomendados pela IA no Brasil: 29 citações em cinco superfícies* (versão 2026-11-28) [Conjunto de dados]. Zenodo. https://doi.org/10.5281/zenodo.24641012
