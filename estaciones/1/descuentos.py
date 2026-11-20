"""Cálculo de descuentos del módulo de pedidos."""

TASAS = {"VIP": 0.20, "ESTUDIANTE": 0.10, "GENERAL": 0.0}


def aplicar_descuento(monto, categoria, tope=None):
    """Devuelve el monto final. `tope` limita el descuento máximo en dinero."""
    descuento = monto * TASAS.get(categoria, 0.0)
    if tope is not None and descuento > tope:
        descuento = tope
    return round(monto - descuento, 2)
