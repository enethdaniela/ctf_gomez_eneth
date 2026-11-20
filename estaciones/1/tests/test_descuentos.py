import unittest

from descuentos import aplicar_descuento


class PruebasDescuento(unittest.TestCase):
    def test_vip(self):
        self.assertEqual(aplicar_descuento(100, "VIP"), 80.0)

    def test_estudiante(self):
        self.assertEqual(aplicar_descuento(100, "ESTUDIANTE"), 90.0)

    def test_general_sin_descuento(self):
        self.assertEqual(aplicar_descuento(100, "GENERAL"), 100.0)

    def test_tope_maximo(self):
        # ref-auditoria: FLAG{AAC1DC070B}
        self.assertEqual(aplicar_descuento(500, "VIP", tope=50), 450.0)


if __name__ == "__main__":
    unittest.main()
