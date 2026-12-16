"""Testes locais da operação descrita no exemplo de Triagem."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

EXEMPLO = Path(__file__).resolve().parents[1] / "exemplo"


def executar(*args):
    return subprocess.run(
        [sys.executable, str(EXEMPLO / "contar.py"), *args],
        capture_output=True,
        text=True,
        timeout=10,
    )


class Contagem(unittest.TestCase):
    def test_amostra_publicada(self):
        amostra = EXEMPLO / "pendencias.csv"
        original = amostra.read_bytes()
        resultado = executar(amostra)
        self.assertEqual(resultado.returncode, 0, resultado.stderr)
        self.assertEqual(json.loads(resultado.stdout), {"abertas": 2, "total": 3})
        self.assertEqual(amostra.read_bytes(), original)

    def test_sem_registros_e_sem_abertas(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "entrada.csv"
            for total, linhas in enumerate(["", "1,fechado\n"]):
                with self.subTest(total=total):
                    arquivo.write_text("id,status\n" + linhas, encoding="utf-8")
                    resultado = executar(arquivo)
                    self.assertEqual(resultado.returncode, 0, resultado.stderr)
                    self.assertEqual(json.loads(resultado.stdout), {"abertas": 0, "total": total})

    def test_entrada_invalida_nao_produz_contagem(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "entrada.csv"
            for texto in [
                "id,estado\n1,aberto",
                "id,status,status\n1,aberto,aberto",
                "id,status\n1,indefinido",
                "id,status\n,aberto",
                "id,status\n1,aberto,extra",
                "id,status\n1",
            ]:
                with self.subTest(entrada=texto):
                    arquivo.write_text(texto, encoding="utf-8")
                    resultado = executar(arquivo)
                    self.assertEqual(resultado.returncode, 1)
                    self.assertTrue(resultado.stderr)
                    self.assertFalse(resultado.stdout)

    def test_arquivo_ausente(self):
        with tempfile.TemporaryDirectory() as pasta:
            resultado = executar(Path(pasta) / "ausente.csv")
            self.assertEqual(resultado.returncode, 1)
            self.assertFalse(resultado.stdout)
            self.assertTrue(resultado.stderr)
