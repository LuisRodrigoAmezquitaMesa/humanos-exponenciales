"""Tests del núcleo determinista de P5 (priorizador, engine local). Solo stdlib.

Correr desde la raíz del repo:  python -m unittest discover -s tests
"""
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "50_P5_LLM_API_Priorizacion"))
import priorizador  # noqa: E402


class TestCuadrante(unittest.TestCase):
    def test_quadrants(self):
        self.assertEqual(priorizador._cuadrante(74, 100), "quick-win")   # alto impacto, fácil
        self.assertEqual(priorizador._cuadrante(70, 40), "apuesta")      # alto impacto, complejo
        self.assertEqual(priorizador._cuadrante(40, 90), "incremental")  # bajo impacto, fácil
        self.assertEqual(priorizador._cuadrante(30, 30), "descartar")    # bajo impacto, complejo


class TestPriorizarLocal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = os.path.join(ROOT, "50_P5_LLM_API_Priorizacion", "casos_ejemplo.json")
        with open(path, encoding="utf-8") as f:
            cls.casos = json.load(f)["casos"]
        cls.ranking = priorizador.priorizar_local(cls.casos)

    def test_t01_es_quick_win_y_primero(self):
        top = self.ranking[0]
        self.assertEqual(top["tarea"], "T-01")
        self.assertEqual(top["cuadrante"], "quick-win")

    def test_ranking_ordenado_desc(self):
        totales = [r["score_total"] for r in self.ranking]
        self.assertEqual(totales, sorted(totales, reverse=True))

    def test_scores_en_rango(self):
        for r in self.ranking:
            self.assertTrue(0 <= r["score_impacto"] <= 100)
            self.assertTrue(0 <= r["score_facilidad"] <= 100)
            self.assertIn(r["cuadrante"], {"quick-win", "apuesta", "incremental", "descartar"})


if __name__ == "__main__":
    unittest.main()
