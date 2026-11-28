> Texto da versão 3.1, publicada em https://zenodo.org/records/24636977. Os arquivos da pasta `data/` são os do zip do mesmo registro.

# Como sistemas de IA citam sites de pequenas empresas brasileiras: um estudo de quatro casos com dados de Google Search Console e Bing Webmaster Tools

**Autor:** Lucas Ferraz (Lucas Ferraz SEO, Belo Horizonte, Brasil) · ORCID: 0009-0004-1265-7226
**Versão:** 3.1 · **Data:** agosto de 2026 (versão 1.0); setembro de 2026 (versão 2.0); novembro de 2026 (versões 3.0 e 3.1) · **Licença:** CC BY 4.0 (texto e dados desta versão)

---

## Abstract (EN)

Generative AI systems such as Google's AI features, Microsoft Copilot and ChatGPT increasingly answer commercial questions by citing external websites, yet little public evidence describes which pages of small and medium businesses (SMBs) actually get surfaced, and how the two dominant ecosystems differ. This study analyzes first-party platform data (Google Search Console "Generative AI features" report and Bing Webmaster Tools "AI Performance" report) for four Brazilian SMB websites across four unrelated sectors (B2C jewelry, B2C real estate, B2B IT services and B2B engineering) over a three-month window (18 May to 17 August 2026). We find a divergence between ecosystems: Google's AI surfaces predominantly informational content (74% to 94% of AI impressions), whereas commercial and comparison intent accounted for 69% of the sampled citations in Copilot and Bing partner integrations in two of the four cases and 48% in a third; the fourth case had too small a sample. Between 10 and 13 August 2026 we also observe a rise in AI exposure, on Bing in all four sites and on Google in three of them. Because the four sites were optimized by the author and no control group exists, findings describe the behavior of AI-structured SMB sites rather than establishing causality. All data are first-party. Brand-free series and totals are distributed with this version; page URLs and query texts are not, for client confidentiality. Any site owner can repeat the procedure on their own site with the same tools.

**Keywords:** generative engine optimization, GEO, AI search, LLM citation, small and medium business, Google AI Overviews, Bing Copilot, Brazil.

## Resumo (PT)

Sistemas de IA generativa como os recursos de IA do Google, o Microsoft Copilot e o ChatGPT respondem cada vez mais a perguntas comerciais citando sites externos, mas há pouca evidência pública sobre quais páginas de pequenas e médias empresas (PMEs) são efetivamente citadas e como os dois principais ecossistemas se diferenciam. Este estudo analisa dados de plataforma (relatório "Recursos de IA generativa" do Google Search Console e relatório "AI Performance" do Bing Webmaster Tools) de quatro sites de PMEs brasileiras em quatro setores independentes (joias B2C, imóveis B2C, serviços de TI B2B e engenharia B2B), ao longo de três meses (18 de maio a 17 de agosto de 2026). Observa-se uma divergência entre os ecossistemas: a IA do Google surfaceia predominantemente conteúdo informacional (74% a 94% das impressões de IA), enquanto, nas citações amostradas do Copilot e das integrações de parceiros do Bing, a intenção comercial e de comparação somou 69% em dois dos quatro casos e 48% em um terceiro; o quarto teve amostra insuficiente. Entre 10 e 13 de agosto de 2026 registra-se também uma alta de exposição em IA, no Bing nos quatro sites e no Google em três deles. Como os quatro sites foram otimizados pelo autor e não há grupo de controle, os achados descrevem o comportamento de sites de PME estruturados para IA, sem estabelecer causalidade. Todos os dados são de origem primária. Séries e totais sem marca acompanham esta versão; as URLs das páginas e os textos das consultas não, por confidencialidade dos clientes. Qualquer dono de site pode repetir o procedimento no próprio site com as mesmas ferramentas.

**Palavras-chave:** generative engine optimization, GEO, busca com IA, citação por LLM, pequena e média empresa, IA Overviews, Bing Copilot, Brasil.

---

## 1. Introdução

A busca por informação comercial está migrando de listas de links para respostas geradas por inteligência artificial. Pesquisas recentes de mercado indicam que quase metade dos consumidores brasileiros já usa plataformas de IA para pesquisar e decidir compras [1], enquanto estudos independentes mostram queda expressiva na taxa de cliques dos resultados orgânicos quando respostas de IA aparecem no topo da página [2]. Nesse cenário, aparecer em primeiro lugar no buscador deixou de ser suficiente: a disputa passou a incluir ser citado dentro da própria resposta da IA.

A literatura acadêmica sobre o que direciona tráfego orgânico a sites é consolidada. Baye, De los Santos e Wildenbeest [3], analisando milhares de sites de varejo, mostraram que fatores como reconhecimento de marca explicam parte relevante do tráfego orgânico, muitas vezes acima do que o mercado assumia. Falta, porém, evidência equivalente para a camada nova: quais páginas de empresas reais são efetivamente citadas por sistemas generativos, e se os diferentes ecossistemas de IA se comportam de forma parecida.

Este estudo contribui para preencher essa lacuna com dados de plataforma (first-party) de quatro sites de pequenas e médias empresas (PMEs) brasileiras. Em vez de inferir presença em IA por meio de consultas manuais e sujeitas a variação entre sessões, utilizam-se os relatórios oficiais que Google e Microsoft passaram a oferecer aos donos de site: o "Recursos de IA generativa" do Google Search Console e o "AI Performance" do Bing Webmaster Tools. A pergunta central é: **quais páginas de PMEs são surfaceadas por IA, e como diferem os dois principais ecossistemas quanto à intenção de busca que geram cada citação?**

## 2. Dados e método

### 2.1 Amostra

Quatro sites de PMEs brasileiras, todos clientes de uma mesma agência (a do autor) e otimizados sob a mesma metodologia. Os quatro cobrem setores independentes entre si, escolhidos por diversidade (dois B2C e dois B2B; um de produto e três de serviço). Cada empresa é descrita só por segmento, ICP, serviços ou produtos e região atendida:

| Caso | Segmento e modelo | ICP | Serviços ou produtos | Região atendida | Páginas com impressão de IA no Google |
|---|---|---|---|---|---|
| A | Joalheria online, B2C | Consumidor que compara e compra joias pela internet | Joias, alianças e anéis | Brasil | 306 |
| B | Imobiliária, B2C | Pessoa que quer comprar, vender ou alugar imóvel | Compra, venda e aluguel de imóveis | Minas Gerais | 1.000 (limite do export) |
| C | Serviços de TI, B2B | Empresa sem TI interna ou que quer reforçar a equipe | Suporte e gestão de TI, backup em nuvem e segurança da informação | Paraná e Brasil | 60 |
| D | Engenharia civil, B2B | Quem vai construir, reformar ou regularizar uma obra | Projetos de engenharia residenciais, comerciais e industriais | São Paulo e Brasil | 21 |

### 2.2 Fontes de dados

**Google Search Console, relatório "Recursos de IA generativa" (Beta):** exporta impressões do site em recursos de IA da Busca do Google, com quebras por página, país e dispositivo. Métrica principal: impressões.

**Bing Webmaster Tools, relatório "AI Performance" (Beta):** exporta citações do site por fontes descritas pela plataforma como "Microsoft Copilots and Partners". A documentação pública da Microsoft descreve essas fontes como Microsoft Copilot, resumos gerados por IA no Bing e "integrações de parceiros selecionados", sem nomear os parceiros. Por isso, as citações deste relatório são tratadas aqui como do ecossistema Copilot e parceiros, sem atribuição a um assistente específico. O relatório fornece a série diária de citações e um relatório de "grounding queries" com intenção, tópico, citações e "citation share" (a fração das citações daquela pergunta atribuída ao site).

Ambos os relatórios são rotulados como Beta pelas plataformas. Os rótulos de intenção e tópico das grounding queries são gerados por IA, conforme aviso da própria Microsoft.

### 2.3 Janela e coleta

Janela de três meses, de 18 de maio a 17 de agosto de 2026: de 18 de maio a 16 de agosto no Google Search Console (91 dias) e de 19 de maio a 17 de agosto no Bing Webmaster Tools (91 dias, com as lacunas descritas em 2.4). Coleta em 18 e 19 de agosto de 2026, via exportação CSV oficial dos dois painéis. O relatório de IA generativa do Search Console já estava disponível para as quatro propriedades na data da coleta, durante a liberação gradual que o Google iniciou em 3 de junho de 2026 e concluiu para todos os sites em 31 de agosto de 2026 [7]; o filtro de três meses do próprio relatório trouxe o histórico desde 18 de maio. Classificação de tipo de página (informacional, comercial, institucional, home) feita por inspeção de URL: páginas em subdiretórios de blog e slugs em formato de pergunta ("o que é", "como", "qual", "quanto custa", "diferença entre") foram classificadas como informacionais; páginas de produto, categoria e serviço, como comerciais.

### 2.4 Duas ressalvas de amostragem no Bing

Os dados do Bing têm duas camadas de amostragem que limitam contagens absolutas, mas não o padrão:

1. A série diária de citações tem lacunas em dois casos (Caso A sem dados de 14/06 a 15/07, 32 dias; Caso D sem dados de 29/06 a 31/07, 33 dias), e a série do Caso D só começa em 30/05. São 59 dias com dado no Caso A e 47 no Caso D; as médias diárias do Bing usam só os dias com dado. Os totais reportados são, portanto, **pisos**, não totais reais.
2. O relatório de grounding queries é uma amostra ainda menor: a soma das citações por pergunta é bem inferior ao total da série diária (por exemplo, no Caso B, 2.358 citações somadas nas perguntas contra 3.605 na série diária). Por isso, o relatório de perguntas é usado aqui para descrever o **padrão de intenção**, não para contagem absoluta.

## 3. Resultados

### 3.1 Volume de exposição em IA

Em três meses, os quatro sites acumularam exposição substancial em recursos de IA do Google e citações no ecossistema Copilot/parceiros.

**Tabela 1. Exposição em IA por caso (18/05 a 17/08/2026).**

| Caso | Impressões IA Google | Média/dia (Google) | Citações Bing (piso) | Média/dia (Bing) |
|---|---|---|---|---|
| A (joias) | 154.222 | 1.695 | 2.894 | 49 |
| B (imóveis) | 107.595 | 1.182 | 3.605 | 40 |
| C (TI) | 8.626 | 95 | 1.469 | 16 |
| D (engenharia) | 4.462 | 49 | 417 | 9 |

O volume acompanha o porte e o alcance do site, com os dois casos B2C de maior catálogo (A e B) acima dos dois B2B de nicho estreito (C e D). No Google a diferença é de uma ordem de grandeza; no Bing é menor, e o Caso A teve cerca de duas vezes as citações do Caso C. O Brasil concentrou entre 94% e 98% das impressões de IA do Google em todos os casos. Portugal, Angola e Moçambique somaram de 33% (Caso B) a 73% (Caso C) das impressões de fora do Brasil.

### 3.2 Alta de exposição em agosto

Comparando a média diária da primeira semana de agosto (01 a 07) com a da janela de 10 a 13 de agosto, observa-se alta nos quatro casos no Bing e em três dos quatro no Google.

**Tabela 2. Variação da média diária: 01-07/08 versus 10-13/08.**

| Caso | Google (impressões) | Bing (citações) |
|---|---|---|
| A (joias) | -1% | +33% |
| B (imóveis) | +48% | +67% |
| C (TI) | +60% | +83% |
| D (engenharia) | +218% | +99% |

No Google, três dos quatro sites tiveram seu pico diário de todo o trimestre em 12 de agosto de 2026. O Caso A, cuja base já era alta e estável, foi o único sem salto relevante no Google, mas ainda registrou alta no Bing. A alta nos quatro casos no Bing e em três no Google, em setores independentes, é mais consistente com uma mudança de ecossistema (expansão de recurso de IA na janela) do que com flutuação de um único painel.

### 3.3 O achado central: intenção diverge entre ecossistemas

O resultado mais robusto do estudo é o contraste entre os dois ecossistemas quanto ao tipo de conteúdo que geram exposição.

No **Google**, as impressões de IA vêm predominantemente de conteúdo informacional, em formato pergunta-resposta:

**Tabela 3. Composição das impressões de IA do Google por tipo de página.**

| Caso | Informacional | Comercial | Home | Institucional |
|---|---|---|---|---|
| A (joias) | 77% | 19% | 4% | 0% |
| B (imóveis) | 84% | 10% | 5% | 0% |
| C (TI) | 94% | 2% | 3% | 0% |
| D (engenharia) | 74% | 25% | 0% | 0% |

Os percentuais da Tabela 3 usam a soma das impressões por página, que passa do total diário do site nos quatro casos. No Caso B, cobrem as 1.000 páginas do arquivo exportado. Por arredondamento, a soma da linha pode ficar em 99%.

No **Bing/Copilot**, a intenção comercial e de comparação soma a maior parte das citações amostradas nos casos A e B e 48% no Caso C. A Tabela 4 mostra a distribuição das citações amostradas nas grounding queries por rótulo de intenção.

**Tabela 4. Composição das citações Bing por intenção da pergunta (amostra de grounding queries).**

| Caso | Comercial | Comparação | Informacional | Outros |
|---|---|---|---|---|
| A (joias) | 24,5% | 44,6% | 27,2% | 3,7% |
| B (imóveis) | 68,7% | 0,0% | 31,0% | 0,3% |
| C (TI) | 47,5% | 1,0% | 31,7% | 19,8% |
| D (engenharia) | n/d | n/d | n/d | 100% (uma pergunta, sem rótulo) |

No Caso A, intenção comercial e de comparação somam 69% das citações; no Caso C, intenção comercial mais "learn and solve" e "research" somam 67%. O Caso B, imobiliário, é o de maior fatia comercial (69%). O Caso D tem amostra insuficiente de perguntas (uma única pergunta, sem rótulo de intenção) para leitura de composição.

Em síntese, nos casos A, B e C o conteúdo informacional tem 77% a 94% das impressões de IA do Google, enquanto as perguntas informacionais têm 27% a 32% das citações amostradas no Bing. Perguntas de decisão ("qual escolher", "onde comprar", "qual a diferença") prevalecem nos casos A e B. O Caso D não permite a comparação.

### 3.4 Fatia da marca por pergunta (citation share)

O relatório do Bing informa, por pergunta, a fração das citações atribuída ao site. Alguns valores altos ilustram o teto alcançável por PMEs em perguntas específicas, descritas aqui pelo tema para não identificar as empresas:

- Caso B (imóveis): pergunta informacional sobre bairros 50,2%; pergunta sobre aluguel de um tipo de imóvel 36,0% (comercial); consulta de marca da própria empresa 100%.
- Caso A (joias): pergunta sobre ideias de presente 43,4% (comercial); pergunta sobre preço de produto 42,9% (comercial); pergunta sobre a diferença entre dois tipos de produto 42,1% (comparação).
- Caso C (TI): pergunta sobre o papel da área de TI 48,4%; pergunta sobre gestão do serviço 38,9% (research); pergunta que compara dois métodos técnicos 27,8% (comparação).
- Caso D (engenharia): pergunta sobre custo de obra 28,6% (preço).

Em perguntas de cauda longa e bem delimitadas, uma PME pode responder por mais de um terço, e às vezes por metade, de todas as citações que a IA distribui naquela pergunta.

### 3.5 Dispositivo varia entre os casos

A quebra por dispositivo das impressões de IA do Google não separa B2C de B2B nesta amostra. Os casos B2C tiveram maioria em celular (A com 79%, B com 61%), e o caso de TI corporativo teve maioria em computador (C com 64%). O Caso D, também B2B, teve maioria em celular (61%). O computador só foi maioria em um dos dois casos B2B.

## 4. Discussão

Os resultados são compatíveis, com dados de plataforma e em três dos quatro casos, com a hipótese de que "ser encontrado" e "ser recomendado" são camadas distintas da presença digital, com requisitos de conteúdo diferentes. A IA do Google, integrada ao maior índice de busca do mundo, tende a surfacear conteúdo que responde dúvidas, o que favorece páginas informacionais bem estruturadas. Os assistentes conversacionais do ecossistema Copilot/parceiros, usados mais frequentemente para pedir recomendações e comparações, tendem a citar páginas que ajudam na decisão de compra.

Para a prática de otimização, a implicação é direta: uma estratégia que só produza conteúdo informacional pode ganhar exposição no Google e ainda assim ficar de fora das recomendações dos assistentes, e vice-versa. A cobertura das duas camadas exige tanto conteúdo de dúvida quanto páginas comerciais e de comparação claras. O caso de engenharia (D), o menor da amostra, é ilustrativo: apesar de ter apenas 21 páginas com impressão, 25% de sua exposição no Google já vem de páginas de serviço, a maior proporção comercial do grupo, o que sugere que a estrutura da página pesa mais do que o volume do site.

A alta de agosto, por fim, é um lembrete de que a exposição em IA depende também da expansão dos próprios recursos das plataformas, fora do controle do dono do site. Monitorar as duas plataformas em série temporal permite distinguir efeito de otimização de efeito de ecossistema.

## 5. Limitações

Este é um estudo de casos múltiplos, não um experimento controlado, e suas conclusões devem ser lidas nesses limites:

1. **Sem causalidade.** Os quatro sites foram otimizados pelo autor e não há grupo de controle de sites não otimizados. O estudo descreve o comportamento de sites estruturados para IA; não demonstra que a otimização causou a exposição.
2. **Viés de seleção.** A amostra é de conveniência (clientes da mesma agência) e não representa as PMEs brasileiras em geral. n=4.
3. **Amostragem das plataformas.** Os dados do Bing são amostrais, com lacunas de série em dois casos e um relatório de perguntas que é amostra de amostra. As contagens são pisos.
4. **Unidades diferentes nas duas plataformas.** No Google, a composição vem do tipo de página, classificado pela URL; no Bing, vem do rótulo de intenção da pergunta. As duas medidas não são equivalentes.
5. **Rótulos gerados por IA.** As classificações de intenção e tópico das grounding queries são produzidas pela própria plataforma e podem conter erro.
6. **Recursos em Beta e janela única.** Os dois relatórios estão em fase Beta e podem mudar de metodologia. A janela é de um único trimestre; efeitos sazonais não são isolados.
7. **Variação entre sessões.** Respostas de IA variam entre sessões e usuários; os relatórios de plataforma agregam essa variação, mas não a eliminam.

Trabalhos futuros com grupo de comparação (sites otimizados versus não otimizados no mesmo nicho), amostra maior e múltiplas janelas temporais poderiam testar causalidade e generalização.

## 6. Conclusão

Com dados de plataforma de quatro PMEs brasileiras em setores independentes, este estudo documenta uma diferença entre os dois principais ecossistemas de busca com IA: a IA do Google favorece conteúdo informacional (74% a 94% das impressões), enquanto a intenção comercial e de comparação somou 69% das citações amostradas do Copilot e das integrações de parceiros do Bing em dois casos e 48% em um terceiro. Documenta ainda uma alta de exposição entre 10 e 13 de agosto de 2026, nos quatro casos no Bing e em três no Google. Os achados são consistentes com a ideia de que a presença digital em IA opera em duas camadas complementares e reproduzíveis por qualquer dono de site com Google Search Console e Bing Webmaster Tools. As limitações de desenho recomendam cautela: trata-se de descrição de casos otimizados, não de prova de causalidade.

## Disponibilidade de dados

O arquivo dados-sem-marca-3-1.zip acompanha esta versão. Ele traz as séries diárias do Google e do Bing, as impressões por dispositivo, os totais por país e por tipo de página, as citações por intenção, os perfis dos casos e um dicionário de variáveis. Permite refazer as Tabelas 1, 2 e 4, a divisão por dispositivo e os percentuais por país, e somar a Tabela 3. Nomes, domínios, URLs e textos das consultas não são distribuídos, por confidencialidade das empresas; por isso a classificação da Tabela 3 e os percentuais da seção 3.4 não podem ser refeitos por terceiros. O acesso aos arquivos das versões 1.0 e 2.0 foi restringido em 28 de novembro de 2026; os metadados dessas versões continuam públicos. A licença CC BY 4.0 vale para o texto e para os dados desta versão.

## Referências

[1] Optimiza Marketing. *O Mapa da Busca no Brasil 2026.* Relatório de pesquisa, julho de 2026.

[2] Ahrefs. *AI Overviews Reduce Clicks by 34.5%.* Estudo com 300.000 palavras-chave, 2025.

[3] Baye, M. R.; De los Santos, B.; Wildenbeest, M. R. *Search Engine Optimization: What Drives Organic Traffic to Retail Sites?* Journal of Economics & Management Strategy, v. 25, n. 1, p. 6-31, 2016. DOI: 10.1111/jems.12141.

[4] Google. *Relatório de desempenho: recursos de IA generativa.* Documentação do Google Search Console, 2026.

[5] Microsoft. *AI Performance report.* Documentação do Bing Webmaster Tools, 2026.

[6] BrightLocal. *Local Consumer Review Survey 2026.* Relatório de pesquisa, 2026.

[7] Google. *Introducing Search Generative AI performance reports in Search Console.* Google Search Central Blog, junho de 2026, com nota de atualização de 31 de agosto de 2026. https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports

## Histórico de versões

**Versão 3.1 (novembro de 2026).** Dados sem marca e correção de números e leituras, refeitos a partir dos arquivos originais. (1) Entram os dados sem marca e, em 2.1, a descrição de cada caso por segmento, ICP, serviços ou produtos e região. (2) Em 2.1, 2.3 e 2.4, corrigidos o número de casos de produto e de serviço, os dias do Search Console (91, não 90), as lacunas do Bing e o início da série do Caso D. (3) Em 3.1, corrigidas a comparação de volume no Bing e a participação dos países de língua portuguesa. (4) Na Tabela 2, variações do Bing recalculadas sem arredondar as médias antes (B de +68% para +67%, C de +85% para +83%, D de +100% para +99%); o texto passa a dizer que a alta no Google ocorreu em três casos. (5) Na Tabela 3, páginas de categoria do Caso A e fichas de imóvel do Caso B passam a comercial, como manda a regra de 2.3 (informacional de 78% para 77% em A e de 86% para 84% em B). (6) Tabela 4 com uma casa decimal; a soma de intenção comercial e de comparação do Caso A passa de 70% para 69%, e a do Caso C com "learn and solve" e "research", de 68% para 67%. (7) A afirmação de que o padrão se repete nos quatro setores foi retirada. (8) Em 3.5, incluído o Caso D, que contradiz a separação entre B2C e B2B. (9) Em 3.3, retirada a menção à página mais citada do Caso D, sem arquivo que a sustente, e acrescentada em 5 a limitação sobre unidades diferentes. Resumo, discussão e conclusão ajustados a essas correções.

**Versão 3.0 (novembro de 2026).** Revisão de confidencialidade, sem alteração de números, tabelas de resultado ou conclusões. (1) Na tabela da seção 2.1, o setor dos casos A e B passou a ser descrito só pela categoria geral. (2) Em 3.4, o texto literal das perguntas foi substituído pelo tema, com os mesmos percentuais. (3) A seção de disponibilidade de dados, o abstract e o resumo passaram a informar que os dados não são distribuídos e que o acesso aos arquivos das versões 1.0 e 2.0 está restrito. Esta versão contém só o artigo em PDF.

**Versão 2.0 (setembro de 2026).** Revisão de método, sem alteração de dados, tabelas ou números. (1) Em 2.2, a frase que atribuía ao ChatGPT parte das citações do relatório do Bing foi substituída: a documentação pública da Microsoft descreve as fontes como Microsoft Copilot, resumos gerados por IA no Bing e "integrações de parceiros selecionados", sem nomear parceiros, e o relatório não separa as citações por assistente. Por coerência, o resumo, o abstract e a conclusão passam a falar em "Copilot e integrações de parceiros do Bing". (2) Em 2.3, foram acrescentadas a janela de cada plataforma e a situação de acesso ao relatório do Search Console na data da coleta (liberação gradual iniciada em 3 de junho de 2026 e concluída para todos os sites em 31 de agosto de 2026). O material suplementar da versão 2.0 era o mesmo da versão 1.0; os dois estão restritos.

**Versão 1.0 (19 de agosto de 2026).** Publicação original.
