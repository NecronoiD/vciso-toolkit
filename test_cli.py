import unittest
from datetime import date
from pathlib import Path

from comite import evaluate, load

TODAY = date.fromisoformat("2026-03-06")


class ExampleTests(unittest.TestCase):
    def setUp(self):
        self.rows = load(Path(__file__).parent / "ejemplos/comite.csv")

    def report(self):
        return evaluate(self.rows, TODAY)[0]

    def invalid(self):
        with self.assertRaises(ValueError):
            self.report()

    def test_agenda(self):
        self.assertIn("4 riesgos | 3 avisos", self.report())

    def test_cierre(self):
        self.rows[3]["evidencia"] = ""
        self.invalid()

    def test_duplicado(self):
        self.rows.append(self.rows[1])
        self.invalid()

    def test_aceptacion(self):
        self.rows[2]["revision"] = ""
        self.invalid()

    def test_vencimiento(self):
        self.rows[1]["fecha_limite"] = TODAY.isoformat()
        self.assertNotIn("VENCIDA", self.report())

    def test_sin_avisos(self):
        self.assertFalse(evaluate(self.rows[3:], TODAY)[1])
