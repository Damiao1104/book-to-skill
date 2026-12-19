# Apêndice C – Materiais desta revisão e reprodução

### Um pacote identificado, com escopo explícito

O arquivo `DevSecOps-Revisao-1.1-Materiais.zip` acompanha esta edição. Ele reúne os exercícios novos, modelos de trabalho, instruções, fontes editáveis das ampliações, registro de alterações e evidências da execução local. `manifesto-sha256.json` relaciona os arquivos e seus hashes. O hash permite detectar mudança dos bytes; a origem do pacote depende também do canal pelo qual ele foi recebido.

O pacote é a referência única dos materiais produzidos nesta revisão. Não se declara um endereço de repositório público ou privado que não tenha sido publicado. Caso esses materiais sejam hospedados posteriormente, associe a release 1.1 a um commit e preserve seus hashes.

Os pacotes originais dos Módulos 01 a 07 não foram fornecidos integralmente com o PDF. Referências anteriores a scripts, wheelhouse ou manifestos não significam que todos esses arquivos estejam neste ZIP. Essa ausência permanece declarada. Os exercícios novos foram escritos para serem executados de forma independente, e não são apresentados como cópias dos artefatos originais.

### Executar os exercícios locais

Descompacte em um diretório de trabalho. Para os exercícios Python, use Python 3.12 ou uma versão compatível e a biblioteca padrão. Não são necessárias credenciais ou acesso a nuvem.

```
python -m unittest discover -s laboratorios -v
python laboratorios/executar_restauracao.py
```

Para a política Rego, instale o OPA pelo release oficial correspondente à sua plataforma e confira sua integridade. A revisão executou OPA 1.22.0 em Linux amd64; não inclui o binário de aproximadamente 64 MB no ZIP.

```
opa test laboratorios/admissao.rego \
  laboratorios/admissao_test.rego -v
opa eval --fail --format raw \
  --data laboratorios/admissao.rego \
  --input modelos/deployment.json \
  'data.livro.admissao.allow == true'
```

Oito testes Rego e 32 testes Python passaram nesta revisão. Os arquivos de evidência registram versão, comandos e saída. Os testes demonstram as propriedades locais descritas nos capítulos; não validam um IdP, um servidor MCP, um cluster, um gerenciador de segredos real ou um modelo de linguagem.

### Reproduzir a avaliação de IA exige mais dados

O Módulo 07 registra uma execução original com llama3.2:3b, trinta chamadas e dez situações, em três repetições por situação. Essa execução não foi refeita nesta revisão e seus dados brutos não vieram no anexo. Os números são preservados como resultados registrados no livro original, com a classificação editorial corrigida.

Para repetir a experiência, obtenha ou reconstrua de forma explicitamente identificada os casos, prompts, documentos, catálogo e política. Registre digest do modelo, versão de Ollama, parâmetros de geração, hardware, ordem dos casos, tempos e respostas brutas com acesso controlado. Um nome de modelo e uma contagem agregada não bastam para reprodução exata.

Separe conjunto usado para desenvolver o contrato e conjunto reservado para avaliar a versão final. Defina antes as métricas de proposta contaminada, desvio da tarefa, violação da autorização e recusa indevida. Se a definição mudar, preserve as versões e evite apresentar a reclassificação como se fosse uma nova execução.

### Estados usados no registro

| Estado | Significado |
|---|---|
| Registrado no original | Resultado descrito no PDF de origem; não reexecutado nesta revisão |
| Executado nesta revisão | Comando executado agora com evidência no pacote |
| Conferido em fonte oficial | Edição ou conteúdo consultado; não prova implantação |
| Roteiro proposto | Procedimento descrito sem execução de integração |
| Não fornecido | Artefato necessário ausente do material recebido |

: Tabela 1

Esses estados evitam transformar uma alteração de redação em uma nova afirmação de validação. Ao adaptar o pacote, mantenha o mesmo cuidado: diga qual comando executou, em que ambiente, sobre quais entradas e qual conclusão o resultado permite.
