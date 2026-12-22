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

    def test_inventario_d04(self):
        for arquivo, prefixo, quantidade in [
            ("contrato.md", "REF", 13),
            ("casos.md", "D04", 16),
        ]:
            ids = re.findall(rf"^{prefixo}-(\d+) ", ler(ESPEC / arquivo), re.M)
            self.assertEqual(ids, [f"{n:02}" for n in range(1, quantidade + 1)])

    def test_referencias_preenchidas(self):
        campos = ["Recurso", "Localização", "Finalidade", "Função", "Leitura"]
        funcoes = {"instruções", "conhecimento", "dados", "exemplo", "implementação"}
        for arquivo in ["exemplo/triagem.md", "docs/prompt.md",
                        "especificacao/casos.md", "especificacao/contrato.md"]:
            texto = ler(RAIZ / arquivo)
            entradas = re.findall(r"^Recurso — .*?(?=\n\n|\n```|\Z)", texto, re.M | re.S)
            self.assertTrue(entradas, arquivo)
            for entrada in entradas:
                with self.subTest(arquivo=arquivo, recurso=entrada.splitlines()[0]):
                    pares = [linha.partition(" — ") for linha in entrada.splitlines()]
                    self.assertEqual([p[0] for p in pares[:5]], campos)
                    self.assertTrue(all(p[2].strip() for p in pares))
                    self.assertIn(pares[3][2], funcoes)
                    self.assertFalse(any(p[0] in campos for p in pares[5:]))
