REPO = "o repositório do livro"
E = [
("01-03.md", "O último comando deve mostrar `(3, 12)` para reproduzir a versão usada nesta edição. Se o sistema não disponibilizar o módulo venv, instale o componente por um canal oficial da sua distribuição antes de continuar.",
 "O último comando deve mostrar `(3, 12)` ou superior; os laboratórios foram validados com Python 3.12. Se `python3 -m venv` falhar no Ubuntu ou no Debian, instale o componente pelo gerenciador da distribuição (`sudo apt install python3-venv`) antes de continuar."),
("01-03.md", "O Gitleaks será usado para procurar padrões de segredos. Para Linux x86-64, crie `instalar-gitleaks.sh` com o conteúdo abaixo. A pasta de destino é informada como argumento e deve ficar fora do checkout do laboratório:",
 "O Gitleaks será usado para procurar padrões de segredos. Para Linux x86-64, crie `instalar-gitleaks.sh` com o conteúdo abaixo (o arquivo também está em `modulo-01/` no repositório do livro). A pasta de destino é informada como argumento e deve ficar fora do checkout do laboratório:"),
("01-03.md", "O resultado esperado é a confirmação de checksum e a versão `8.24.3`. A versão foi fixada para reproduzir o laboratório; isso não significa que seja a mais recente ou a escolha permanente para produção.",
 "O resultado esperado é a linha `gitleaks_8.30.1_linux_x64.tar.gz: OK` seguida da versão `8.30.1`. A versão foi fixada para reproduzir o laboratório; isso não significa que seja a mais recente ou a escolha permanente para produção. Em macOS ou Linux ARM, troque o nome do arquivo pelo da sua plataforma, como mostra o Apêndice A."),
("01-05.md", "Crie `.github/workflows/ci.yml` com o conteúdo seguinte. Os arquivos Python serão fornecidos integralmente no mini projeto. Os SHAs das actions abaixo correspondem às referências v4 e v5 consultadas na preparação desta edição; novas versões exigem revisão, não substituição automática sem avaliação.",
 "Crie `.github/workflows/ci.yml` com o conteúdo seguinte. Os arquivos Python aparecem integralmente no mini projeto. Cada action está fixada pelo SHA completo do commit, com a versão correspondente em comentário (`# v7.0.1`). O comentário é para pessoas; quem decide o que roda é o SHA. Ferramentas como Dependabot e Renovate leem esse comentário para propor atualizações, que devem passar por revisão como qualquer outra mudança."),
("01-05.md", "O instalador faz download do release oficial e valida checksum. Não usa uma sequência `curl | sh` nem desabilita TLS. O Python executa testes com biblioteca padrão, portanto não existe um passo fictício de instalação de dependências de terceiros.",
 "O instalador faz download do release oficial e valida checksum. Não usa uma sequência `curl | sh` nem desabilita TLS. Os testes usam apenas a biblioteca padrão do Python, por isso o workflow não tem passo de instalação de dependências: não há nada a instalar."),
("01-05.md", "### Estudo de caso: o resultado do autor\n\nNa execução de GitHub Actions fornecida pelo autor, a action",
 "### Estudo de caso: uma varredura real e o que ela permite concluir\n\nEm uma execução do GitHub Actions que fiz ao preparar este laboratório, a action"),
("01-08.md", "Escolha três serviços fictícios com criticidades diferentes. Preencha a matriz\n\n`modelos/programa.csv` do pacote desta revisão.",
 "Escolha três serviços fictícios com criticidades diferentes. Preencha a matriz `modulo-01/modelos/programa.csv` do repositório do livro, que traz uma linha de exemplo."),
("01-99-encerramento.md", "uma conclusão sustentada pelo resultado do Gitleaks do autor e uma conclusão que ele não permite.",
 "uma conclusão sustentada pelo resultado do Gitleaks descrito no capítulo 1.5 e uma conclusão que ele não permite."),
("01-99-encerramento.md", "Use o `.gitignore` e o instalador do capítulo 1.3 e o workflow do capítulo 1.5. A distribuição complementar contém esses arquivos já separados. No laboratório, crie `tests` com `mkdir -p tests`.",
 "Use o `.gitignore` e o instalador do capítulo 1.3 e o workflow do capítulo 1.5. A pasta `modulo-01/` do repositório do livro contém todos esses arquivos prontos. Se for digitar, crie a pasta de testes com `mkdir -p tests`."),
("01-99-encerramento.md", "- Gitleaks, release usado no laboratório: https://github.com/gitleaks/gitleaks/releases/tag/v8.24.3",
 "- Gitleaks, release usado no laboratório: https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1"),
]
M = [
("01-03.md", "#!/usr/bin/env bash\nset -euo pipefail\ndestino=", "modulo-01/instalar-gitleaks.sh"),
("01-05.md", "name: CI do laboratorio", "modulo-01/.github/workflows/ci.yml"),
("01-99-encerramento.md", "from dataclasses import dataclass", "modulo-01/pedidos.py"),
("01-99-encerramento.md", "import unittest\n\nfrom pedidos", "modulo-01/tests/test_pedidos.py"),
]
