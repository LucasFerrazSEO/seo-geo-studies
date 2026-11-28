# Reputação no Google de negócios locais: avaliações, nota, recência e respostas em 480 Perfis da Empresa de serviços em quatro capitais do Brasil (novembro de 2026)

**Autor:** Lucas Ferraz (Lucas Ferraz SEO, Belo Horizonte, Brasil) · ORCID 0009-0004-1265-7226
**Estudos relacionados:** "Fontes que as IAs citam" (DOI 10.5281/zenodo.24620182) e "O que trava sites de empresas de serviço" (https://lucasferrazseo.com/blog/benchmark/erros-em-sites-de-empresas/), do mesmo autor. Este estudo tem DOI próprio.
**Protocolo de contagem:** 1.0 (2026-11-28) · **Licença:** CC BY 4.0 · **Página do estudo:** https://lucasferrazseo.com/blog/benchmark/reputacao-no-google-de-negocios-locais/

## Pergunta

Como está a reputação pública no Google dos negócios locais de serviço que aparecem quando alguém procura o serviço na própria cidade: quantas avaliações eles têm, que nota, com que frequência recebem avaliação nova e quanto o dono responde?

## Amostra e coleta

- **Seis segmentos de serviço:** dentista, advogado, escritório de contabilidade, clínica de estética, oficina mecânica e psicólogo.
- **Quatro capitais, uma por região:** Belo Horizonte, São Paulo, Curitiba e Recife.
- **24 buscas** no Google Maps no formato "{segmento} em {cidade}", idioma pt-BR, país Brasil, lidas pela SerpApi (engine `google_maps`) em 2026-11-28. Cada busca devolveu 20 perfis: **480 Perfis da Empresa**, sem repetição entre buscas.
- **Nível 1 (480 perfis):** número de avaliações e nota média exibidos no resultado.
- **Nível 2 (120 perfis):** em cada busca, cinco perfis em posições espalhadas (1, 5, 10, 15 e 20; se a posição não tinha avaliação, o vizinho mais próximo com avaliação). Para cada um, a primeira página de avaliações em ordem "mais recentes" (engine `google_maps_reviews`): **1.183 avaliações**, em geral as 10 mais recentes de cada perfil.
- Custo da coleta: 144 consultas à SerpApi. Os arquivos brutos (com nome, endereço e identificador dos perfis) ficam com o autor e não são publicados.

## Medidas

| Medida | Como foi contada |
|---|---|
| Número de avaliações e nota | o que o resultado do Maps exibia no dia da coleta |
| Dias desde a avaliação mais recente | data da coleta menos a data (ISO) da avaliação mais nova lida |
| Perfil com avaliação nos últimos 30 dias / sem avaliação há mais de 90 dias | a partir da medida anterior |
| % de avaliações respondidas | avaliações lidas com resposta do proprietário ÷ avaliações lidas |
| Perfil sem nenhuma resposta / que responde todas | entre as avaliações lidas do perfil |
| Tempo até a resposta | idade da avaliação (data ISO) menos a idade da resposta. O Google mostra a data da resposta só de forma relativa ("2 dias atrás", "3 semanas atrás", "um mês atrás"); por isso o tempo é aproximado, publicado em faixas (até 7 dias, 8 a 30, mais de 30) e como mediana por perfil |

## Resultado geral

**Nível 1, 480 perfis:**

- Mediana de **125 avaliações** por perfil; 57,9% com 100 avaliações ou mais; 1,7% com menos de 10; 1 perfil sem avaliação.
- Mediana da nota **4,9**; 93,3% com nota 4,5 ou maior; 0,6% abaixo de 4.

| Segmento (80 perfis cada) | Mediana de avaliações | Com 100 ou mais | Mediana da nota | Nota 4,5 ou mais |
|---|---|---|---|---|
| Dentista | 246,5 | 83,8% | 4,9 | 91,2% |
| Advogado | 237 | 80,0% | 5,0 | 98,8% |
| Clínica de estética | 146 | 62,5% | 4,9 | 98,8% |
| Oficina mecânica | 123 | 61,2% | 4,7 | 77,2% |
| Escritório de contabilidade | 58,5 | 33,8% | 5,0 | 96,2% |
| Psicólogo | 48,5 | 26,2% | 5,0 | 97,5% |

Por cidade (120 perfis cada), mediana de avaliações: São Paulo 164,5; Curitiba 128,5; Belo Horizonte 126,5; Recife 93.

**Nível 2, 120 perfis e 1.183 avaliações recentes:**

- **39,1%** das avaliações lidas tinham resposta do proprietário; **41,7%** dos perfis não responderam nenhuma das avaliações lidas; 20,8% responderam todas.
- Avaliações com nota até 3: 55, das quais 43,6% respondidas (amostra pequena).
- Mediana de **18 dias** desde a avaliação mais recente; 60,8% dos perfis tiveram avaliação nos últimos 30 dias; 25,8% estavam sem avaliação havia mais de 90 dias.
- Tempo até a resposta (463 respostas): 33,7% em até 7 dias, 30,7% entre 8 e 30 dias, 35,6% depois de 30 dias. Mediana por perfil: 17,1 dias (70 perfis com resposta datada).

| Segmento (20 perfis cada) | Avaliações respondidas | Perfis sem nenhuma resposta | Dias desde a mais recente (mediana) | Sem avaliação há mais de 90 dias |
|---|---|---|---|---|
| Psicólogo | 51,0% | 45% | 109,5 | 55% |
| Dentista | 49,0% | 20% | 9 | 0% |
| Advogado | 39,5% | 40% | 4,5 | 10% |
| Clínica de estética | 38,5% | 35% | 15 | 25% |
| Escritório de contabilidade | 34,9% | 45% | 70 | 45% |
| Oficina mecânica | 20,7% | 65% | 21,5 | 20% |

**Topo da lista contra o resto (descritivo):** nos perfis das posições 1 a 5, a mediana foi de 176,5 avaliações, contra 114,5 nas posições 6 a 20; no nível 2, 45,0% das avaliações lidas tinham resposta nos 48 perfis que estavam entre as posições 1 e 5, contra 35,3% nos 72 das posições 6 a 20, e 29,2% contra 50,0% dos perfis não responderam nenhuma. Isso descreve quem aparece no topo, não explica por que aparece.

## Limites e o que o estudo não prova

- **Padrão descritivo, nunca causa.** O estudo não diz que ter mais avaliações ou responder faz um perfil subir no Maps, nem que gera mais clientes.
- **Amostra do que o Maps mostra, não de todos os negócios.** Os 20 primeiros resultados de uma busca na capital favorecem perfis já estabelecidos; negócios novos ou fora da lista quase não entram (só 1,7% com menos de 10 avaliações). O número é a régua de quem disputa a primeira tela, não a média do mercado.
- **Quatro capitais e seis segmentos.** Não representa cidades pequenas, outros segmentos nem o país inteiro. Nível 2 com 20 perfis por segmento e 30 por cidade: diferenças pequenas entre grupos não se sustentam.
- **Um dia de coleta.** Resultado do Maps muda por dia, local e aparelho; a SerpApi não reproduz a localização exata de quem busca dentro da cidade.
- **Só as avaliações mais recentes.** Recência e respostas leem cerca de 10 avaliações por perfil; perfis com avaliações muito frequentes têm janela curta (dias), perfis com poucas têm janela longa (meses ou anos).
- **Tempo de resposta aproximado e só de quem respondeu.** A data da resposta vem arredondada pelo Google (dias, semanas, meses, anos), e avaliação ainda sem resposta não entra no tempo; avaliações muito recentes ainda podem ser respondidas.
- **Nota alta é a regra.** Com 93,3% dos perfis em 4,5 ou mais, a nota quase não separa um perfil do outro nesta amostra.
- **Sem cliente e sem nome.** Nenhuma linha traz nome, endereço, telefone, site ou identificador do perfil; a posição exata vira faixa (1 a 5, 6 a 20). O estudo não escolheu nem excluiu cliente da agência.

## Arquivos

- `perfis.csv`: uma linha por perfil (480), com segmento, cidade, faixa de posição, número de avaliações, nota e se entrou no nível 2.
- `avaliacoes-recentes.csv`: uma linha por perfil do nível 2 (120), com as medidas de recência, resposta e tempo até a resposta.
- `agregado.csv`: as medidas por recorte (geral, segmento, cidade, faixa de posição).
- `dicionario.csv`: descrição de cada coluna.
- Script que gera os arquivos: `scripts/estudo-e2-reputacao-local.py` (coleta e contagem em 2026-11-28).

## Como citar

Ferraz, L. (2026). *Reputação no Google de negócios locais: avaliações, nota, recência e respostas em 480 Perfis da Empresa de serviços em quatro capitais do Brasil* (protocolo 1.0). Lucas Ferraz SEO. https://lucasferrazseo.com/blog/benchmark/reputacao-no-google-de-negocios-locais/. https://doi.org/10.5281/zenodo.24638361
