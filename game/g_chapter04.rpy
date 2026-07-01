# =============================================================================
# FONDO
# =============================================================================
image fondo = Transform(
    "images/fondo.png",
    fit="cover"
)

# =============================================================================
# CAPÍTULO 4 — "LA ÚLTIMA MANO" + FINALES
# =============================================================================

label capitulo_04:

    scene black with fade
    $ prestamo_mauro = False

    centered "{size=+10}CAPÍTULO 4{/size}\n{size=+4}La Última Mano{/size}"

    # --- ESCENA 4.1 — Casa de Toño (día, última semana) ---
    scene black
    narrador "Casa de Toño. Día. Última semana."

    if confianza_chela >= 0:
        chela "Sea lo que sea que pase esta noche, quiero que sepas algo: el abuelo no te hubiera pedido nunca que hicieras esto. Lo hiciste tú solo."
        toño "Lo sé. Por eso tiene que terminar esta noche, gane o pierda."
        chela "Entonces termínalo. Y vuelve."
    else:
        chela "No sé ni qué decirte ya, Toño."
        toño "Esta noche se acaba todo."
        chela "Ojalá."

    # --- ESCENA 4.2 — Noche final, mesa de Vera ---
    scene black with dissolve
    call entrar_casino

    narrador "Salón vacío. Solo Vera, Mauro como crupier, Renata vigilando la puerta."

    vera "Esta noche no hay límite de manos. Jugamos hasta que tu deuda llegue a cero, o hasta que decidas irte y que el resto se cobre... de otra forma."

    vera "Tú decides cuándo se acaba."

    if plata > 0:
        call menu_cambiar_fichas

    narrador "Varias manos mixtas. Cartas altas, apuestas calculadas, fichas que suben y bajan."

    if fichas >= 100:
        $ quitar_fichas(30)
        $ agregar_fichas(60)
        narrador "Una mano ganada. Otra perdida. El saldo oscila."

    # --- ESCENA 4.3 — El clímax: la mano final ---
    scene fondo with dissolve

    vera "Todo lo que tienes, en esta mesa, ahora. O nos vemos la semana que viene, otra vez, con intereses."

    vera "Tú decides, Antonio. Pero decide ya."

    call ejecutar_qte_final

    call salir_casino

    if qte_final_resultado == "total":
        jump final_a
    elif qte_final_resultado == "parcial":
        jump final_b
    else:
        jump final_c


# =============================================================================
# FINALES
# =============================================================================

label final_a:
    scene black with fade
    centered "{size=+10}FINAL A{/size}\n{size=+4}Cuentas Claras{/size}"

    narrador "Toño liquida toda la deuda en una sola noche."

    vera "La cuenta está cerrada."
    narrador "Vera le ofrece la mano — no para felicitarlo, sino como gesto de que el respeto es real."

    vera "Tu abuelo fue el único Reyes que jugó limpio hasta el final. Tú también."

    narrador "Vera le entrega la fotografía vieja de Don Fausto, Joaquín y ella misma de jóvenes."

    scene black with dissolve
    narrador "Toño sale de \"El Tahúr\" para no volver."

    chela "¿Se acabó?"
    toño "Se acabó."
    chela "Entonces empezamos otra cosa. Los dos."

    narrador "Final agridulce: Toño está libre, pero ha visto un mundo que ya no puede des-ver."

    jump fin_del_juego


label final_b:
    scene black with fade
    centered "{size=+10}FINAL B{/size}\n{size=+4}Plazos{/size}"

    narrador "Toño reduce la deuda a una cifra manejable, pero no la elimina."

    vera "Acepto pagos mensuales. Sin intereses. Reconozco el esfuerzo."

    toño "¿Eso es todo?"
    vera "Es más de lo que le di a tu abuelo."

    scene black with dissolve
    narrador "La historia de los Reyes con \"El Tahúr\" no se ha cerrado del todo. Ha cambiado de forma: de deuda heredada a compromiso elegido."

    chela "¿Cuánto falta?"
    toño "Lo suficiente como para que valga la pena seguir trabajando."
    chela "Entonces seguimos. Juntos."

    jump fin_del_juego


label final_c:
    scene black with fade
    centered "{size=+10}FINAL C{/size}\n{size=+4}La Casa Siempre Gana{/size}"

    narrador "Toño pierde la mano decisiva. La deuda no se reduce."

    vera "Hay otra forma de pagar lo que debes. Dentro de estas paredes."

    toño "..."
    vera "Mauro empezó igual que tú. Mira dónde está ahora."

    scene black with dissolve
    narrador "Meses después."

    narrador "Toño, de pie detrás de una mesa de blackjack, ve entrar a un nuevo jugador asustado."

    mauro "Así que tú eres el nuevo. Siéntate. Las reglas son simples."

    narrador "Exactamente como él entró en el Capítulo 1. La casa siempre gana."

    jump fin_del_juego


label fin_del_juego:
    scene black with dissolve
    call screen resumen_capitulo(4, "La Última Mano — Fin")

    centered "Gracias por jugar\n{size=+4}La Última Mano{/size}"

    return
