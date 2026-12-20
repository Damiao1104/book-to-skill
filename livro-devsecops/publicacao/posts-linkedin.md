# Posts de lançamento — LinkedIn

Sequência de 5 posts em cerca de duas semanas. Trechos entre colchetes são seus para preencher.

Boas práticas para todos:
- **Link no primeiro comentário,** não no texto. O LinkedIn tende a mostrar menos posts com link externo. No texto, escreva "link nos comentários".
- **Primeiras duas linhas:** só elas aparecem antes do "ver mais", por isso cada post abre com a frase mais forte.
- **Imagem:** use a capa (`capa/capa-ebook.jpg`) no post de lançamento; nos outros, um print de terminal ou uma figura do livro rende mais que a capa repetida.
- **Responda aos comentários na primeira hora.**

---

## Post 1 — Aquecimento (D-7)

Um scanner que não encontra nada não prova que o seu software é seguro.

Prova só que aquele scanner, com aquelas regras, naquele código, não encontrou nada. Parece detalhe, mas é aí que nasce boa parte da falsa sensação de segurança nos times de engenharia.

Passei os últimos meses escrevendo sobre essa distância entre o que um controle mostra e o que a gente conclui a partir dele. Em DevSecOps isso aparece o tempo todo:
→ o pipeline verde que não testou o que importava;
→ a auditoria que pede uma evidência que ninguém sabe produzir;
→ o assistente de IA com acesso ao repositório e nenhum limite definido.

Na próxima semana lanço um livro sobre isso. Antes, uma pergunta:

Qual foi o "resultado limpo" que mais te enganou?

#DevSecOps #AppSec #SegurançaDaInformação

---

## Post 2 — Bastidores: o que quebrou quando executei tudo (D-4)

Escrevi um livro técnico e decidi que nenhum resultado entraria no texto sem ter sido executado.

Valeu a pena. Rodar cada laboratório de verdade expôs defeitos que eu nunca teria visto só lendo o código:

1. Registros de horário com fração de segundo eram rejeitados em silêncio. A telemetria e uma regra de detecção pareciam funcionar, mas estavam ignorando eventos.

2. O Kyverno 1.20 recusou o tipo de política que boa parte dos tutoriais ainda ensina.

3. O cosign 3 mudou as opções para assinar e verificar sem o log de transparência. Os comandos de laboratório que circulam por aí simplesmente deixaram de funcionar, e a verificação de uma imagem alterada termina com o código 10, não com 1. Script que só testa "falhou ou não" precisa saber disso.

4. Meu detector de caracteres Unicode invisíveis encontrou um caractere de inversão de texto em um arquivo de um pacote Python. Não era ataque: era um nome de contribuidor legítimo. Lição: o detector acha, a triagem decide.

5. A primeira execução no GitHub Actions falhou porque o .gitignore excluía os dados de um dos laboratórios. Na minha máquina passava, porque os arquivos estavam lá. Num clone limpo, não.

Cada um desses virou parte do livro. Um apêndice registra o que foi executado, com quais versões, e o que ficou de fora.

"Funciona na minha máquina" não é evidência. Um clone limpo é.

#DevSecOps #Kubernetes #SupplyChainSecurity

---

## Post 3 — Lançamento (D0)

Está no ar: **DevSecOps em Profundidade — Do pipeline seguro à IA confiável.**

São 453 páginas, 7 módulos e 60 capítulos sobre uma ideia simples: segurança se demonstra, não se declara.

O percurso:
🔹 Fundamentos e modelagem de ameaças
🔹 Infraestrutura, nuvem, Kubernetes e cadeia de suprimentos
🔹 Segurança de aplicações e APIs, com priorização por EPSS, KEV e VEX
🔹 Detecção, resposta a incidentes e recuperação testada
🔹 Conformidade: ISO 27001, SOC 2, LGPD e o novo panorama regulatório
🔹 Segurança de IA: injeção de prompt, pipelines de ML, MCP e assistentes de código
🔹 Um serviço único, executado de ponta a ponta

Os laboratórios estão em um repositório público, com licença MIT e testes automatizados. Você pode olhar o código antes de decidir se o livro é para você.

É para quem já escreve código ou opera serviços. Não é um curso de programação do zero.

📘 Ebook em PDF e EPUB. Na semana de lançamento, [R$ 39,90 com o cupom XXXX] em vez de R$ 49,90.

Links da Hotmart, da Amazon e do repositório nos comentários.

Se você conhece alguém que vive a briga entre prazo e segurança, marca essa pessoa aqui. 🙏

#DevSecOps #SegurançaDeSoftware #IA #AppSec

**Primeiro comentário:**
Hotmart (PDF + EPUB): [link]
Amazon (Kindle): [link]
Laboratórios no GitHub: https://github.com/Damiao1104/devsecops-em-profundidade

---

## Post 4 — Conteúdo: assistentes de código (D+3)

O seu assistente de IA tem mais acesso que o estagiário que entrou semana passada.

Ele lê o repositório inteiro, executa comandos no terminal e, às vezes, tem um token capaz de publicar código. E ele obedece a instruções escritas em issues, documentação e arquivos de configuração, inclusive em caracteres que você não vê.

No capítulo sobre assistentes e agentes, defendo um princípio que é simples de enunciar e trabalhoso de manter:

**A mudança feita com ajuda de IA passa pelos mesmos controles de qualquer outra mudança, e o agente recebe apenas os poderes que a tarefa exige.**

Na prática:
→ sandbox efêmera e rede de saída restrita;
→ nenhuma credencial de produção;
→ identidade própria, sem permissão de merge;
→ confirmação humana para comandos com efeito;
→ testes, SAST, varredura de segredos e revisão humana, como em qualquer PR.

O assistente não ganha atalhos.

Como o seu time está tratando isso hoje?

#IA #DevSecOps #LLM #SegurançaDaInformação

*(Imagem sugerida: a Figura 6.10.1, `figuras/fig-610-assistente.png`.)*

---

## Post 5 — Fim do cupom (D+6)

Último dia do preço de lançamento de *DevSecOps em Profundidade*.

Uma coisa que ouvi nesta semana: "os laboratórios são gratuitos no GitHub, então para que o livro?"

Justo. O código mostra o que executar. O livro explica por que aquele controle existe, como ler o resultado e, principalmente, o que ele não garante. Sem isso, um laboratório é só um script que termina com "OK".

Até hoje às 23h59, [R$ 39,90 com o cupom XXXX]. Depois volta para R$ 49,90.

Link nos comentários.

#DevSecOps #AppSec

---

## Observações

- O Post 5 cita uma pergunta "ouvida nesta semana". Use-o só se alguém de fato perguntar isso; senão, troque a abertura por "Uma pergunta justa:".
- Hashtags: 3 a 5 por post. Mais que isso não ajuda.
- Se a versão impressa sair, faça um sexto post só para ela, com foto do livro físico.
