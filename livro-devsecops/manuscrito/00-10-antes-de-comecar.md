# Capítulo 0 – Antes de começar: pré-requisitos e autoavaliação

Este livro não ensina programação nem administração de sistemas do zero. Ele parte do pressuposto de que você já escreve código ou opera serviços e quer acrescentar segurança ao seu trabalho. Este capítulo serve para você verificar, em meia hora, se tem a base necessária — e onde reforçá-la se não tiver.

### O que você precisa saber

**Linha de comando.** Navegar entre diretórios, ler e editar arquivos, entender variáveis de ambiente, redirecionamento (`>`, `|`) e códigos de saída (`$?`). Os laboratórios usam Bash.

**Git.** Clonar, criar branch, fazer commit, abrir pull request e ler um `git log`. O capítulo 1.4 revisa Git do ponto de vista da segurança, não do uso básico.

**Python básico.** Ler funções, classes simples e testes com `unittest`. Você não precisa escrever Python avançado; precisa entender o que um código faz para avaliar o que ele protege.

**HTTP.** Métodos, códigos de status (200, 401, 403, 404), cabeçalhos e o que é um token no cabeçalho `Authorization`.

**YAML e JSON.** Ler e escrever estruturas aninhadas, listas e mapas. Workflows, manifestos Kubernetes e políticas usam os dois formatos.

**Contêineres.** Saber o que é uma imagem, um contêiner e um registro. O capítulo 2.3 trata da segurança; não da instalação.

### Autoavaliação

Responda sem consultar. Se errar mais de duas, reserve algumas horas para revisar o tema antes do Módulo 01.

1. O que o comando `echo $?` mostra logo depois de um comando que falhou?
2. Qual é a diferença entre `git fetch` e `git pull`?
3. Um servidor responde 401 a uma requisição. O que isso indica, e em que difere de 403?
4. No YAML abaixo, quantos itens tem a lista `steps`?

   ```yaml
   steps:
     - name: a
       run: echo 1
     - name: b
   ```

5. O que acontece com um arquivo gravado dentro de um contêiner quando ele é removido com `docker rm`?
6. Em Python, o que o teste `self.assertRaises(ValueError)` verifica?

Respostas: (1) o código de saída do último comando; diferente de zero indica falha. (2) `fetch` baixa as referências remotas sem alterar a sua branch; `pull` faz `fetch` e integra (merge ou rebase). (3) 401 indica que a autenticação está ausente ou é inválida; 403 indica que a identidade foi reconhecida, mas não tem permissão. (4) Dois. (5) O arquivo se perde com o contêiner, a menos que estivesse em um volume. (6) Que o bloco de código levanta uma exceção `ValueError`; o teste falha se nada for levantado.

### O que instalar

| Ferramenta | Versão mínima | Usada a partir de |
|---|---|---|
| Git | 2.40 | Módulo 01 |
| Python | 3.12 (testado também com 3.13) | Módulo 01 |
| Docker Engine ou Docker Desktop | 27 | Módulo 02 |
| kind e kubectl | kind 0.33, kubectl 1.37 | Capítulo 2.4 |
| Terraform ou OpenTofu | Terraform 1.9 / OpenTofu 1.8 | Capítulo 2.2 |
| OPA | 1.0 | Capítulo 2.9 |
| Semgrep, pip-audit | via `pip` no ambiente virtual | Módulo 03 |

: Tabela 0.1

O script `ferramentas/verificar-ambiente.sh` do repositório confere o que está instalado e aponta o que falta, sem instalar nada por conta própria.

Hardware recomendado: 4 núcleos, 8 GB de memória e 20 GB livres em disco. O cluster Kubernetes local do Módulo 02 é o item mais exigente; com menos memória, use os roteiros alternativos indicados no Apêndice A.

### Como estudar com eficiência

- Leia o capítulo inteiro antes de executar o laboratório.
- Escreva, antes de rodar um comando, o resultado que você espera. A comparação entre o esperado e o observado é onde o aprendizado acontece.
- Guarde as saídas em uma pasta `evidencias/`. Ao final do livro, você terá um portfólio que mostra o que sabe fazer.
- Se travar, consulte o `README.md` do módulo no repositório, que lista os erros mais comuns e suas causas.
