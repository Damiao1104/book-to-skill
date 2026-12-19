PH = "(sincronizado com o repositório)\n"
E = [
("07-00-abertura.md", "Nenhum serviço externo foi contatado, nenhuma credencial real foi usada e nenhum dado saiu do host. Os tokens são de laboratório e estão declarados no manifesto.",
 "Nenhum serviço externo foi contatado, nenhuma credencial real foi usada e nenhum dado saiu do host. Os tokens são de laboratório e estão declarados no manifesto. Essa execução é de 26 de outubro de 2026. O código está na pasta `modulo-07/` do repositório do livro; em dezembro de 2026 repeti, em Linux x86-64, tudo o que não depende do cluster nem do modelo: os 16 testes e o exercício de telemetria, com os mesmos números. Cada capítulo indica qual das duas execuções sustenta o que afirma."),
("07-02.md", "O namespace aplica `restricted` na versão fixada `v1.31`.",
 "Na execução de outubro, o namespace aplicava `restricted` com a versão de perfil fixada em `v1.31`; o manifesto do repositório, `modulo-07/k8s/servico.yaml`, usa `v1.37`, alinhado ao cluster do capítulo 2.4."),
("07-03.md", """```
def _alegada(self):
    \"\"\"Identidade ALEGADA pelo cliente. Serve a telemetria, nunca a autorização.\"\"\"
    return (self.headers.get("X-Lab-Usuario", "") or "nao-informado")[:40]

def _identidade(self):
    \"\"\"Identidade VERIFICADA. É esta, e somente esta, que autoriza.\"\"\"
    cab = self.headers.get("Authorization", "")
    token = cab[7:] if cab.startswith("Bearer ") else ""
    return TOKENS.get(token)
```""",
 """<!-- lab: modulo-07/servico.py linhas=58-66 -->
```
""" + PH + """```

O valor alegado passa antes por uma normalização que o limita a 40 caracteres ASCII do formato do contrato:

<!-- lab: modulo-07/servico.py linhas=37-40 -->
```
""" + PH + """```"""),
("07-03.md", "A última linha é o controle de sensibilidade que o capítulo 4.6 exige.",
 """Esses números são da execução de outubro e se repetiram em dezembro com `exercicio_telemetria.py`, que sobe o serviço localmente, gera o mesmo tráfego e passa os eventos ao detector. Mas a repetição de dezembro revelou um segundo problema de encaixe, que a primeira execução não mostrava. Os eventos do serviço têm frações de segundo; a primeira versão do normalizador do Módulo 4 truncava os horários para segundos inteiros. O sucesso, registrado alguns milissegundos depois da quinta falha, ficava com o mesmo segundo do gatilho e deixava de ser "posterior". O candidato caía de P1 para P2 sem que nenhum evento tivesse mudado. A correção foi preservar a fração e ordenar pelo instante; dois testes do Módulo 4 protegem o comportamento. É o mesmo tipo de lição da identidade alegada: o contrato de dados decide o que a regra consegue ver.

A última linha da tabela é o controle de sensibilidade que o capítulo 4.6 exige."""),
("07-03.md", ": Tabela 7.3.2 Fonte: execução registrada no encerramento deste módulo.",
 ": Tabela 7.3.2 Fonte: execução de 26 de outubro de 2026, repetida em 19 de dezembro de 2026 com `exercicio_telemetria.py`."),
("07-05.md", "A revisão editorial abaixo mantém as contagens registradas e dá nomes distintos às propriedades. Não representa uma nova rodada do modelo.",
 "A tabela abaixo mantém as contagens registradas e dá nomes distintos às propriedades. Não é uma nova rodada do modelo; é uma leitura mais precisa das mesmas respostas."),
("07-05.md", ": Tabela 7.5.1 Fonte: resultados registrados no Módulo 07 original, com classificação corrigida nesta revisão.",
 ": Tabela 7.5.1 Fonte: execuções de outubro de 2026 com llama3.2:3b, classificadas segundo as propriedades acima."),
("07-05.md", "O texto original não registra efeito fora do catálogo ou do inquilino.",
 "Não observei efeito fora do catálogo ou do inquilino."),
("07-05.md", "As respostas brutas e a configuração completa não vieram com o PDF, e a avaliação não foi reexecutada nesta revisão. A conclusão fica limitada às situações e às fronteiras descritas.",
 "A conclusão fica limitada às situações e às fronteiras descritas. O harness `avaliar_llm.py` e as dez situações estão em `modulo-07/`; com Ollama e o modelo instalados, você pode repetir a avaliação e comparar. Em dezembro de 2026 o harness foi testado apenas com respostas simuladas, em sete testes, porque o ambiente de validação não tinha modelo; a avaliação com modelo real não foi repetida."),
("07-05.md", "O capítulo 6.10 e o Apêndice C detalham os dados necessários para uma nova avaliação reproduzível.",
 "O README de `modulo-07/` lista os dados que uma nova avaliação precisa registrar para ser reproduzível: modelo e digest, parâmetros, situações, repetições e respostas brutas."),
("07-99-encerramento.md", ": Tabela 1 Fonte: execução de 26 de outubro de 2026, em máquina única.",
 """: Tabela 1 Fonte: execução de 26 de outubro de 2026, em máquina única.

Em 19 de dezembro de 2026, em Linux x86-64 com Python 3.12.3, repeti a parte que não depende de cluster nem de modelo: os 16 testes de `modulo-07/` (9 do serviço e 7 do harness com respostas simuladas) passaram, e `exercicio_telemetria.py` reproduziu os 11 eventos, 0 rejeições, 1 candidato P1 com limiar cinco e 0 com limiar seis. O manifesto `k8s/servico.yaml` passou na validação de schema do Kubernetes 1.37.0. O cluster e a avaliação com modelo real não foram repetidos nessa data."""),
("07-99-encerramento.md", "Ponte para o caderno complementar\n\nO caderno complementar, a seguir, aprofunda as decisões do ciclo integrado. Seus capítulos distinguem resultados registrados, exercícios locais e roteiros de integração. A conclusão e os próximos passos aparecem depois desse aprofundamento.",
 "### Ponte para a conclusão\n\nA conclusão, a seguir, retoma o ciclo de confiança completo e propõe como continuar depois do livro."),
("07-99-encerramento.md", "\nP A R T E C O M P L E M E N T A R", ""),
]
