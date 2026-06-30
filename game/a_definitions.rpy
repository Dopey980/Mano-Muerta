# =============================================================================
# LA ÚLTIMA MANO — Definiciones, personajes y variables globales
# =============================================================================

define tono = Character("Tono", color="#c8a96e")
define chela = Character("Chela", color="#8ecae6")
define mauro = Character("Mauro", color="#a8dadc")
define vera = Character("Vera", color="#e63946")
define renata = Character("Renata", color="#9d4edd")
define guardia = Character("Guardia", color="#6c757d")
define narrador = Character(None)

# --- Variables de inventario ---
default plata = 0
default fichas = 0
default deuda_total = 80000

# --- Variables de progreso ---
default qte1_exito = False
default qte2_exito = False
default qte3_exito = False
default qte_final_resultado = "ninguno"  # "total", "parcial", "fallo"
default confianza_chela = 0
default prestamo_mauro = False
default en_casino = False
default mostrar_hud = True

# Apuestas internas para QTEs
default apuesta_actual = 0
default eleccion_ruleta = "rojo"
default apuesta_final_tipo = "conservadora"

init python:
    import random

    def formato_dinero(cantidad):
        """Formatea un entero como moneda ($80.000)."""
        s = "{:,}".format(int(cantidad))
        return "$" + s.replace(",", ".")

    def recibir_plata(cantidad):
        store.plata += cantidad

    def gastar_plata(cantidad):
        if store.plata >= cantidad:
            store.plata -= cantidad
            return True
        return False

    def cambiar_plata_a_fichas(cantidad):
        if cantidad > 0 and store.plata >= cantidad:
            store.plata -= cantidad
            store.fichas += cantidad
            return True
        return False

    def fichas_a_plata(cantidad):
        if cantidad > 0 and store.fichas >= cantidad:
            store.fichas -= cantidad
            store.plata += cantidad
            return True
        return False

    def agregar_fichas(cantidad):
        store.fichas += cantidad

    def quitar_fichas(cantidad):
        cantidad = min(cantidad, store.fichas)
        store.fichas -= cantidad
        return cantidad

    def modificar_deuda(cantidad):
        store.deuda_total = max(0, store.deuda_total + cantidad)

    def aplicar_fichas_a_deuda():
        """Al cerrar la noche, las fichas restantes reducen la deuda."""
        reduccion = store.fichas
        if reduccion > 0:
            reduccion = min(reduccion, store.deuda_total)
            store.deuda_total -= reduccion
            store.fichas = 0
        return reduccion

    def prestamo_mauro_fichas():
        """Préstamo informal: +200 fichas, +5000 a la deuda."""
        store.fichas += 200
        store.deuda_total += 5000
        store.prestamo_mauro = True
