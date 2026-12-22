# Politica de mudancas do servico de pedidos (modelo ficticio)

**Objetivo.** Toda mudanca implantada em producao tem revisao independente
e verificacoes automaticas aprovadas ANTES da implantacao.

**Escopo.** Servico `pedidos`; mudancas de codigo, configuracao e infraestrutura.

**Criterio local verificavel.**
1. Revisor diferente do autor.
2. Aprovacao anterior a implantacao.
3. Checks obrigatorios com resultado `success` (falha ou "ignorado" nao atende).
4. Evidencia ligada ao mesmo servico e commit da implantacao.

**Excecoes.** Registradas antes ou durante o evento, com desvio especifico,
autoridade, motivo, controle compensatorio e validade. A excecao NAO apaga
o desvio; ela documenta a decisao de risco.

**Dono:** ____  **Revisao:** anual ou apos incidente  **Versao:** 1.0
