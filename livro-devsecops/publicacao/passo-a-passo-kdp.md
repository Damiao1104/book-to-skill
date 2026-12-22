# Passo a passo: publicar na Amazon KDP

Endereço: **kdp.amazon.com** (entre com a sua conta Amazon). Os nomes dos botões podem variar um pouco conforme a versão da página.

Arquivos (pasta `livro-devsecops/`):

| Uso | Arquivo |
|---|---|
| Ebook, manuscrito | `saida/DevSecOps-em-Profundidade.epub` |
| Ebook, capa | `capa/capa-ebook.jpg` |
| Impresso, miolo | `saida/DevSecOps-em-Profundidade-miolo.pdf` |
| Impresso, capa | `capa/capa-kdp.pdf` |
| Descrição | `publicacao/descricao-amazon.html` |
| Palavras-chave e categorias | `publicacao/metadados-kdp.md` |

---

## Etapa 0 — Conta (uma vez só)

1. No topo da página, clique no **nome da sua conta** (ou em **"Sua conta"**).
2. Preencha **"Informações de pagamento"** (banco para receber os royalties).
3. Preencha **"Informações fiscais"** (entrevista fiscal). Sem ela a KDP não deixa publicar.

---

## Etapa 1 — Ebook Kindle

### 1.1 Criar o título
1. No menu do topo, clique em **"Estante"**.
2. Clique no botão **"+ Criar"**.
3. Em **"eBook Kindle"**, clique em **"Criar eBook"**.

### 1.2 Aba "Detalhes do eBook Kindle"
| Campo | O que preencher |
|---|---|
| Idioma | Português |
| Título do livro | `DevSecOps em Profundidade` |
| Subtítulo | `Do pipeline seguro à IA confiável: proteja e comprove a segurança do seu software` |
| Série | deixe em branco |
| Número da edição | `1` |
| Autor | Nome: `Damião` · Sobrenome: `dos Santos` |
| Colaboradores | deixe em branco |
| Descrição | abra `descricao-amazon.html` no navegador, selecione todo o texto exibido, copie e cole no editor. Confira se os títulos e as listas ficaram formatados |
| Direitos de publicação | **"Eu tenho os direitos autorais e os direitos de publicação necessários"** |
| Público principal | conteúdo sexualmente explícito: **Não**; faixa etária: deixe em branco |
| Marketplace principal | **Amazon.com.br** |
| Categorias | clique em **"Escolher categorias"** e busque as três de `metadados-kdp.md` |
| Palavras-chave | as 7 de `metadados-kdp.md`, uma por campo |
| Opção de lançamento | **"Estou pronto para lançar meu eBook agora"** |

Clique em **"Salvar e continuar"**.

### 1.3 Aba "Conteúdo do eBook Kindle"
1. **Gerenciamento de direitos digitais (DRM):** escolha Sim ou Não. Não é possível mudar depois.
2. **Manuscrito:** clique em **"Carregar manuscrito do eBook"** e escolha o arquivo `.epub`. Espere aparecer "Manuscrito carregado com sucesso".
3. **Capa do eBook Kindle:** escolha **"Carregar uma capa que você já tem"** → **"Carregar sua imagem de capa"** → `capa-ebook.jpg`.
4. **Conteúdo gerado por IA:** a KDP pergunta se você usou ferramentas de IA. **Responda Sim** e indique texto e imagens. Partes do texto, da capa e das figuras foram geradas com IA, e a KDP exige que isso seja informado.
5. **Visualizar o eBook:** clique em **"Iniciar visualizador"** e folheie no tablet, no celular e no Kindle. Confira o sumário, as tabelas, os códigos e as figuras.
6. **ISBN do eBook:** opcional; pode deixar em branco.

Clique em **"Salvar e continuar"**.

### 1.4 Aba "Preço do eBook Kindle"
1. **KDP Select:** deixe a caixa **DESMARCADA**. Se marcar, você não pode vender na Hotmart.
2. **Territórios:** **"Todos os territórios (direitos mundiais)"**.
3. **Marketplace principal:** Amazon.com.br.
4. **Royalties e preço:** escolha **35%** e digite **49,90** em Amazon.com.br. Os outros países são convertidos automaticamente; revise se quiser.
5. **Empréstimo de livros:** como preferir.
6. Leia os termos e clique em **"Publicar seu eBook Kindle"**.

A revisão leva até 72 horas. Você recebe um e-mail quando o livro estiver à venda.

---

## Etapa 2 — Livro impresso (capa comum)

### 2.1 Criar a partir do ebook
1. Volte em **"Estante"**.
2. Na linha do ebook, clique em **"+ Criar capa comum"** (ou "Criar livro de bolso"). Assim os dados são copiados.

### 2.2 Aba "Detalhes da capa comum"
Os campos vêm preenchidos do ebook. Confira e clique em **"Salvar e continuar"**.

### 2.3 Aba "Conteúdo da capa comum"
1. **ISBN:** **"Obter um ISBN gratuito da KDP"** (só para vender na Amazon) ou **"Usar meu próprio ISBN"**. O ISBN não pode ser trocado depois.
2. **Data de publicação:** deixe em branco para usar a data do lançamento.
3. **Opções de impressão:**
   - Tinta e papel: **"Tinta preta e papel branco"**
   - Tamanho do corte: **"Selecionar um tamanho diferente"** → **6,69 x 9,61 pol (17 x 24,4 cm)**
   - Sangria: **"Sem sangria"**
   - Acabamento da capa: **Brilhante** ou **Fosco**
4. **Manuscrito:** **"Carregar manuscrito de capa comum"** → `DevSecOps-em-Profundidade-miolo.pdf`.
5. **Capa:** **"Carregar uma capa que você já tem (somente PDF)"** → `capa-kdp.pdf`.
   - Deixe **desmarcada** a opção que diz que a capa já tem código de barras: a KDP imprime o código no retângulo branco.
6. **Conteúdo gerado por IA:** responda como no ebook.
7. **Visualizador do livro:** clique em **"Iniciar visualizador"**.
   - Folheie as páginas e confira a capa, a lombada e a contracapa.
   - Se aparecer algum alerta, anote o texto exato e me mande.
   - Se estiver tudo certo, clique em **"Aprovar"**.
8. **Resumo:** a página mostra o **custo de impressão**. Anote o valor.

Clique em **"Salvar e continuar"**.

### 2.4 Aba "Direitos e preços da capa comum"
1. **Territórios:** "Todos os territórios".
2. **Marketplace principal:** escolha **Amazon.com.br** se aparecer; senão, **Amazon.com**.
3. **Preço:** use o custo de impressão anotado na fórmula de `precos.md`: preço = (custo + royalty desejado) ÷ 0,60.
4. **Recomendado:** antes de publicar, clique em **"Solicitar cópias de prova"** e confira o livro físico (impressão, margens, lombada).
5. Clique em **"Publicar seu livro de capa comum"**.

---

## Se algo der errado
- **Erro no upload:** copie a mensagem exata da KDP e me envie.
- **Alerta de margem ou de resolução no visualizador:** tire um print da página indicada.
- **Medidas da capa diferentes:** com 452 páginas, a capa deve ter 14,648 x 9,86 pol e lombada de 1,018 pol.
