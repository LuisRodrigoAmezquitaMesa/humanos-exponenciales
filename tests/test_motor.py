"""Smoke tests del motor y la cadena P2 (offline, sin llamar a la API). Solo stdlib.

Correr desde la raíz del repo:  python -m unittest discover -s tests
"""
import io
import json
import os
import sys
import unittest
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "20_P2_Automatizacion_Rutina"))
import runner  # noqa: E402


class TestMotorArchivos(unittest.TestCase):
    def test_archivos_del_motor_existen(self):
        for p in [
            "00_Motor/prompts/prompt_A_inventario_asis.md",
            "00_Motor/prompts/prompt_B_diagnostico.md",
            "00_Motor/prompts/prompt_C_ruteo_bateria.md",
            "00_Motor/metodos_tiempos/rubricas.md",
            "00_Motor/plantillas/ficha_proceso_SURA.md",
            "00_Motor/plantillas/registro_actividad.md",
        ]:
            self.assertTrue(os.path.exists(os.path.join(ROOT, p)), f"falta {p}")


class TestCadenaPasoA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = os.path.join(ROOT, "20_P2_Automatizacion_Rutina", "entrada_ejemplo.json")
        with open(path, encoding="utf-8") as f:
            cls.entrada = json.load(f)
        cls.system, cls.user = runner.construir_paso_a(cls.entrada)

    def test_placeholders_reemplazados(self):
        # Tras la sustitución no debe quedar ningún {{...}} de los datos clave.
        self.assertNotIn("{{traza", self.system)
        self.assertNotIn("Excel GIROP", self.system)  # referencia eliminada del proyecto

    def test_system_incluye_prompt_y_plantilla(self):
        self.assertIn("PROMPT A", self.system)
        self.assertIn("ficha_proceso_SURA", self.system)

    def test_contrato_a_exporta_tiempo_observado(self):
        # A debe pedir tiempo_observado_min (B solo recibe el YAML de A; sin esto pierde las duraciones).
        self.assertIn("tiempo_observado_min", self.system)

    def test_user_incluye_la_traza(self):
        self.assertIn("Depurar bandeja de correo", self.user)


class _FakeResp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.close()


class TestStreamingSSE(unittest.TestCase):
    """El parser SSE de _stream_claude (sin red): acumula text_delta y captura stop_reason."""

    def test_parse_stream(self):
        sse = (
            b'event: content_block_delta\n'
            b'data: {"type":"content_block_delta","delta":{"type":"thinking_delta","thinking":""}}\n\n'
            b'data: {"type":"content_block_delta","delta":{"type":"text_delta","text":"Hola "}}\n\n'
            b'data: {"type":"content_block_delta","delta":{"type":"text_delta","text":"mundo"}}\n\n'
            b'data: {"type":"message_delta","delta":{"stop_reason":"end_turn"}}\n\n'
        )
        orig = urllib.request.urlopen
        urllib.request.urlopen = lambda req, timeout=600: _FakeResp(sse)
        try:
            texto, stop = runner._stream_claude({"model": "x"}, "k")
        finally:
            urllib.request.urlopen = orig
        self.assertEqual(texto, "Hola mundo")   # ignora thinking_delta, une text_delta
        self.assertEqual(stop, "end_turn")


if __name__ == "__main__":
    unittest.main()
