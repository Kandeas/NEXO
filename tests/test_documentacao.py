"""Coerência editorial da edição publicada. Nenhum modelo é chamado."""

import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

RAIZ = Path(__file__).resolve().parents[1]
ESPEC = RAIZ / "especificacao"


def ler(caminho):
    return caminho.read_text(encoding="utf-8")


class Documentacao(unittest.TestCase):
    def test_links_locais(self):
        for arquivo in RAIZ.rglob("*.md"):
            if any(p in (".venv", ".git") for p in arquivo.parts):
                continue
            for url in re.findall(r"\]\(([^)]+)\)", ler(arquivo)):
                alvo = urlsplit(url)
                if alvo.scheme or alvo.netloc:
                    continue
                with self.subTest(arquivo=arquivo.name, destino=url):
                    destino = arquivo.parent / unquote(alvo.path) if alvo.path else arquivo
                    self.assertTrue(destino.resolve().is_relative_to(RAIZ))
                    self.assertTrue(destino.exists())
                    if alvo.fragment:
                        self.assertIn(f'id="{alvo.fragment}"', ler(destino))

    def test_modelos_correspondem_a_especificacao(self):
        modelos = sorted((RAIZ / "esqueletos").glob("*.md"))
        self.assertEqual(len(modelos), 9)
        for modelo in modelos:
            with self.subTest(modelo=modelo.name):
                elemento = modelo.stem.split("-")[0]
                referencia = ler(ESPEC / (elemento + ".md"))
                blocos = re.findall(r"^````markdown\n(.*?)^````$", referencia, re.M | re.S)
                self.assertIn(ler(modelo), blocos)

    def test_fichas_e_casos(self):
        texto = "\n".join(ler(p) for p in ESPEC.glob("*.md"))
        grupos = {"PRJ": 6, "LOC": 5, "AGE": 10, "MEM": 6, "SKL": 9,
                  "TOL": 9, "PRM": 7, "DAT": 7, "AC": 16}
        esperados = [f"{grupo}-{i:02d}" for grupo, n in grupos.items() for i in range(1, n + 1)]
        encontrados = re.findall(r"^### ([A-Z]{2,3}-\d\d) — ", texto, re.M)
        self.assertCountEqual(encontrados, esperados)

    def test_exemplo_sincronizado(self):
        texto = ler(RAIZ / "exemplo" / "triagem.md")
        for linguagem, nome in [("python", "contar.py"), ("csv", "pendencias.csv")]:
            blocos = re.findall(r"^```" + linguagem + r"\n(.*?)^```$", texto, re.M | re.S)
            self.assertIn(ler(RAIZ / "exemplo" / nome), blocos)
