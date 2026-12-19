# Preços sugeridos — Amazon e Hotmart

**Decisão (19/12/2026): Amazon sem KDP Select + Hotmart, R$ 49,90 nos dois canais.**

Na KDP, ao cadastrar o ebook:
- deixe **desmarcada** a opção "Inscrever no KDP Select";
- escolha o plano de royalties de **35%** e o preço de R$ 49,90 na Amazon.com.br.

Na Hotmart, entregue dois arquivos, gerados por `python3 -I ferramentas/construir.py tudo`:
- `saida/DevSecOps-em-Profundidade-digital.pdf`: capa + miolo, com marcadores e sumário clicável;
- `saida/DevSecOps-em-Profundidade.epub`.

Valores de referência de 19/12/2026. Confira as taxas antes de publicar; os números marcados com (*) não puderam ser confirmados em página oficial.

## Regras que definem a estratégia

- **Ebook na Amazon.com.br, royalty de 70%:** preço entre R$ 5,99 e R$ 31,99, e o livro **precisa estar no KDP Select** para vendas no Brasil. O royalty é 70% de (preço − entrega), com entrega de R$ 0,30 por MB.
- **KDP Select exige exclusividade digital:** enquanto o livro estiver no Select, o ebook (inclusive em PDF) não pode ser vendido em outro lugar, **Hotmart incluída**.
- **Ebook com royalty de 35%:** preço entre R$ 1,99 e R$ 400, sem exclusividade e sem custo de entrega.
- **Hotmart:** 9,9% + R$ 2,49 por venda aprovada (valor fixo novo, desde 21/09/2026). Impostos do produtor não estão incluídos.
- **Livro impresso:** a KDP pode não imprimir para a Amazon.com.br (*); confira em "Direitos e preços" se o marketplace .com.br aparece. O formato 17 × 24 cm é "large trim" (largura acima de 6,12 pol), que custa mais por página.

Ou seja: **não dá para ter os 70% da Amazon e vender o ebook na Hotmart ao mesmo tempo.**

## Cenário recomendado: Amazon sem Select + Hotmart

| Canal | Preço | Você recebe por venda |
|---|---|---|
| Amazon.com.br, ebook (35%) | R$ 49,90 | R$ 17,46 |
| Hotmart, PDF + EPUB sem DRM | R$ 49,90 | R$ 42,47 |
| Hotmart, cupom de lançamento | R$ 39,90 | R$ 33,46 |

Por quê:
- O preço é o mesmo nos dois canais, então a Amazon não reduz o seu preço para igualar o de outro canal, e ninguém se sente enganado.
- A Amazon entrega descoberta (busca, recomendações). A Hotmart entrega margem: cada venda lá rende cerca de 2,4 vezes a da Amazon. Mande a sua própria audiência (LinkedIn, comunidade, palestras) para a Hotmart.
- R$ 49,90 é uma premissa para um livro técnico de 463 páginas no Brasil, não um valor pesquisado. Compare com 3 a 5 livros técnicos em português do mesmo porte antes de fechar.

## Alternativa: só Amazon, com KDP Select

| Canal | Preço | Você recebe por venda |
|---|---|---|
| Amazon.com.br, ebook (70%, Select) | R$ 31,99 (teto da faixa) | cerca de R$ 21,13 |

Inclui o Kindle+ (antigo Kindle Unlimited), que paga por página lida. Faz sentido se você não tiver audiência própria para levar à Hotmart. O valor considera um arquivo de cerca de 6 MB; a KDP mostra o tamanho real ao enviar o arquivo. Quanto mais leves as imagens, maior o royalty.

## Livro impresso (Amazon.com, em dólares)

Custo = US$ 1,00 + páginas × custo por página. O custo por página do formato grande diverge entre as fontes (*):

| Custo por página | Custo de impressão (463 p.) | Preço para ganhar cerca de US$ 5 |
|---|---|---|
| US$ 0,012 | US$ 6,56 | US$ 19,26 |
| US$ 0,017 | US$ 8,87 | US$ 23,12 |
| US$ 0,0402 | US$ 19,61 | US$ 41,02 |

Fórmula: preço = (custo de impressão + royalty desejado) ÷ 0,60. Ponha o custo exato que a KDP mostrar na tela "Direitos e preços" e calcule. Sugestão inicial: **US$ 29,99**, ajustada depois de ver o custo real.

Se o custo vier alto, a saída é diagramar em 6 × 9 pol (formato regular). Isso exige refazer a diagramação e a capa.
