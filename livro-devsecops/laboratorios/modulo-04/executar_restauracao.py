import sys
import tempfile
from pathlib import Path

from restauracao import ensaiar_restauracao

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        r = ensaiar_restauracao(Path(tmp) / "ensaio")
    print(f"integrity_check: {r.integridade}")
    print(f"registros conferem: {r.registros_conferem}")
    print(f"hash backup == restaurado: {r.hash_backup == r.hash_restaurado}")
    print(f"duracao do exercicio: {r.duracao_s} s (nao e RTO de servico real)")
    sys.exit(0 if r.aprovado else 1)
