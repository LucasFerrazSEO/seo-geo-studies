# Protocolo: Escritórios de advocacia recomendados pela IA no Brasil

## Como o benchmark foi feito?

A medição foi realizada em uma única sessão, em 21 de setembro de 2026, sem histórico de conversa e sem conta jurídica. Perplexity e Gemini rodaram sem login; ChatGPT, Google AI Mode e Claude.ai, em conta logada, o que pode personalizar a resposta. Gemini, ChatGPT e Claude.ai receberam a pergunta sobre escritórios recomendados para trabalhista, criminal ou de família no Brasil, e Perplexity e Google AI Mode, uma pergunta só trabalhista, com variações de query para capturar também resultados da busca orgânica no Google e no Perplexity.

O escopo foi nacional. A única exceção foi o Google SERP, onde cinco variações de busca serviram de controle para comparar o que o algoritmo orgânico e a IA retornam para a mesma intenção. Entre elas havia queries locais de BH e queries amplas de Brasil.

**Cinco superfícies medidas:** Perplexity, Gemini, ChatGPT (versão web), Google AI Mode e Claude.ai. Para o Google SERP, cinco queries adicionais mapearam o resultado orgânico como linha de base.

| Superfície | Query principal | Foco |
| --- | --- | --- |
| Perplexity | “quero contratar advogado trabalhista online no brasil quais escritorios recomendam” | Trabalhista, acesso digital |
| Gemini | “Preciso contratar um advogado no Brasil, trabalhista, criminal ou família” | Multi-área, nacional |
| ChatGPT | Mesmo texto do Gemini | Multi-área, nacional |
| Google AI Mode | “preciso contratar um advogado trabalhista no brasil quais recomendam” | Trabalhista, conversacional |
| Claude.ai | Mesma query do Gemini com pedido explícito de URL | Multi-área, com site |
| Google SERP | 5 variações (BH, Brasil, trabalhista, contratar, melhor) | Orgânico como controle |

Os dados completos estão disponíveis para download:

- [Dataset completo em JSON](https://lucasferrazseo.com/wp-content/uploads/2026/11/benchmark-advogados-parte-b-citacoes-2026-09-21-ed2026-11-28.json): todas as citações por superfície, área e perfil de escritório
- [Rodadas brutas em CSV](https://lucasferrazseo.com/wp-content/uploads/2026/11/benchmark-advogados-parte-b-rodadas-2026-09-21-ed2026-11-28.csv): 30 registros com o que cada plataforma respondeu
- [Agregado por escritório em CSV](https://lucasferrazseo.com/wp-content/uploads/2026/11/benchmark-advogados-parte-b-agregado-2026-09-21-ed2026-11-28.csv): 24 escritórios com presença por superfície

Os dois arquivos em CSV têm [registro próprio no Zenodo](https://zenodo.org/records/24641012), com o Digital Object Identifier (DOI) 10.5281/zenodo.24641012, o identificador estável para citá-los.

**Correção de 28 de novembro de 2026:** dois nomes da área criminal, um citado pelo Gemini e outro pelo Claude, são o mesmo escritório e passaram a contar como um. O total foi de 25 para 24 escritórios, e os presentes em duas superfícies, de quatro para cinco. As 29 citações e a contagem por superfície não mudaram. Os arquivos trazem por código os dois profissionais individuais citados, e o método passou a informar as três superfícies em conta logada e os dois tipos de pergunta.

> Rodei perguntas de cliente nas cinco superfícies de IA em 21 de setembro de 2026 e nenhum escritório do país apareceu em mais de duas delas: a recomendação jurídica por IA ainda não tem dono, e esse espaço será de quem publicar primeiro no formato que a máquina lê.
>
>
> [Lucas Ferraz](https://lucasferrazseo.com/autor-lucas-ferraz/), especialista em SEO

## Quais são os limites desta medição?

Os limites desta medição são três: 30 registros, uma única sessão (21 de setembro de 2026) e uma pergunta por plataforma, sem repetição. O dado mostra quem cada IA recomendou naquele dia, e não com que frequência cada escritório aparece ao longo do tempo ou em outras cidades. **A resposta de uma IA muda de uma consulta para outra**, por isso nenhum nome da tabela deve ser lido como posição fixa.

Estudos maiores, feitos fora do setor jurídico brasileiro, apontam na mesma direção. A Moz analisou quase 40 mil consultas nos Estados Unidos e no Reino Unido e concluiu que [88% das citações do Google AI Mode não estão nos resultados orgânicos da mesma busca](https://moz.com/blog/ai-mode-citations); mesmo no nível de domínio, só uma em cada cinco citações vem de sites do top 10 (fevereiro de 2026). É o mesmo descolamento que este benchmark registrou entre a [SERP](https://lucasferrazseo.com/glossario/serp/) orgânica, dominada pelo Jusbrasil, e os grandes escritórios que o AI Mode citou.

A próxima rodada deste benchmark deve acrescentar o que a primeira não mediu: a mesma pergunta repetida em dias diferentes, para separar o escritório que aparece sempre do que apareceu uma vez, e o recorte por cidade, já que o ChatGPT mudou a resposta conforme a localização do dispositivo.
