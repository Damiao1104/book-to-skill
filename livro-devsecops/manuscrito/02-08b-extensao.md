# Extensão do capítulo 2.8 – Rotacionar sem perder o consumidor

### A unidade de mudança inclui quem usa o segredo

Trocar o valor em um cofre não completa uma rotação. O consumidor pode manter a credencial antiga em cache, uma tarefa agendada pode usar outra cópia e um processo de recuperação pode depender do valor revogado. O plano precisa inventariar produtores, consumidores, permissões, período de sobreposição e critério para revogação.

Prefira identidade de workload e credencial temporária quando o serviço suportar esse modelo. Quando um segredo estático for necessário, defina dono, finalidade, destino, forma de distribuição, validade e procedimento de retirada. A criptografia de armazenamento não remove cópias em arquivos temporários, variáveis de diagnóstico, logs ou histórico de shell.

### Uma sequência com provas em cada fronteira

Prepare uma credencial nova com o mesmo escopo mínimo. Ative-a sem revogar a anterior quando o mecanismo permitir sobreposição controlada. Migre um consumidor de teste e execute uma operação positiva. Migre os demais consumidores e verifique o uso efetivo. Revogue a credencial antiga e comprove que ela falha, enquanto a nova continua funcionando.

| Etapa | Verificação | Risco que não pode ser ignorado |
|---|---|---|
| Criar | Nova credencial tem escopo correto | Copiar permissões excessivas da antiga |
| Distribuir | Consumidor lê a versão pretendida | Cache e processos ainda não reiniciados |
| Migrar | Operação legítima funciona | Teste de saúde sem uso da credencial |
| Revogar | Credencial anterior é recusada | Sessões ou cópias ainda válidas |
| Encerrar | Inventário, evidências e recuperação atualizados | Registro contendo o próprio segredo |

: Tabela 2.8.1

Se a migração falhar antes da revogação, o retorno pode usar a janela de sobreposição conforme o plano. Depois de uma exposição confirmada, reativar a credencial comprometida não é um retorno seguro. A recuperação deve produzir uma nova credencial e reavaliar o caminho de distribuição.

### Exercício local e seu limite

`CofreDidatico`, em `controles.py`, simula sobreposição, migração do consumidor e revogação em memória com valores fictícios. O teste comprova a transição dentro desse simulador: nova e antiga são aceitas durante a sobreposição; depois, somente a nova permanece aceita. O exercício não implementa um cofre profissional, emissão dinâmica, TLS ou revogação distribuída.

Para validar um gerenciador real, repita o roteiro em ambiente de teste com dois consumidores, um deles com cache. Guarde identificadores de versão e eventos, sem os valores das credenciais. Meça a janela entre o pedido de revogação e a recusa efetiva. Esse ensaio de integração não foi executado nesta revisão.

::: dica
**Dica:** Dica: use uma operação que realmente precise da credencial para validar a migração.
:::

::: atencao
**Atenção:** Atenção: um processo saudável pode continuar usando uma credencial antiga.
:::

::: boas-praticas
**Boas práticas:** Boas práticas: valide a falha da credencial revogada como parte do encerramento.
:::

::: erro-comum
**Erro comum:** Erro comum: registrar a rotação como concluída depois de atualizar apenas o cofre.
:::

Referências: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html https://developer.hashicorp.com/vault/docs/secrets
