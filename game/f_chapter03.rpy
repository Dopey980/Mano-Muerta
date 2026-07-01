# =============================================================================
# FONDO
# =============================================================================
image fondo = Transform(
    "images/fondo.png",
    fit="cover"
)

# =============================================================================
# CAPÍTULO 3 — "SANGRE EN LA MESA"
# =============================================================================

label capitulo_03:

    scene black with fade
    $ prestamo_mauro = False

    centered "{size=+10}CAPÍTULO 3{/size}\n{size=+4}Sangre en la Mesa{/size}"

    # --- ESCENA 3.1 — Casa de Toño (noche) ---
    scene black
    narrador "Casa de Toño. Noche, antes de ir al casino."

    chela "¿Ochenta mil dólares? ¿Y pensabas resolver esto solo, jugando, como si fuera un videojuego?"

    toño "Es la única manera de que esto no caiga sobre ti."

    chela "No quiero que caiga sobre nadie. Ni sobre ti tampoco."

    # --- ESCENA 3.2 — Tercera noche, mesa de Ruleta ---
    scene black with dissolve
    call entrar_casino

    narrador "Tercera noche. Vera dirige personalmente la mesa de ruleta."

    vera "La ruleta no perdona errores de cálculo, Antonio. Es el juego más honesto de la casa: no hay farol que valga contra una bola que ya cayó."

    call menu_cambiar_fichas

    narrador "Varias rondas de ruleta. Pleno, color, docena. Cada apuesta visualiza el riesgo."

    if fichas >= 100:
        $ quitar_fichas(50)
        narrador "Pierde cincuenta fichas en un pleno. Recupera ochenta en color."
        $ agregar_fichas(80)

    # --- ESCENA 3.3 — La verdad sobre Don Fausto ---
    scene fondo with dissolve

    toño "Mauro me dijo que hubo un socio. Alguien que se llevó la mitad y dejó a mi abuelo con toda la deuda."

    narrador "Vera deja de girar la ruleta por un segundo. Es la primera vez que pierde la compostura, apenas."

    vera "Ese socio se llamaba Joaquín Lazcano. Mi hermano. Y si quieres la historia completa, te va a costar más que fichas, Antonio."

    vera "Te va a costar que sigas jugando hasta el final, sin huir, sin trampas, sin lloriqueos. ¿Tenemos un trato?"

    menu:
        "¿Cómo respondes?"

        "Aceptar de inmediato":
            toño "Trato."

        "Exigir más detalles ahora":
            toño "Quiero saber más. Ahora."
            vera "La paciencia también es una apuesta, Antonio. Trato, o te vas."
            toño "Trato."

    # --- ESCENA 3.4 — La ronda decisiva de ruleta ---
    scene fondo with dissolve

    vera "Pon todas tus fichas en una sola tirada. Si ganas, te cuento toda la verdad y reduzco tu deuda. Si pierdes... bueno."

    vera "Rojo o negro, Antonio. Lo más simple del mundo. Y lo más definitivo."

    menu:
        "¿Rojo o negro?"

        "Rojo":
            $ eleccion_ruleta = "rojo"

        "Negro":
            $ eleccion_ruleta = "negro"

    $ apuesta_actual = fichas

    call ejecutar_qte_ruleta("TODO O NADA — Ruleta", eleccion_ruleta)
    $ qte3_exito = _return

    if qte3_exito:
        $ fichas_dobladas = fichas
        $ agregar_fichas(fichas_dobladas)
        $ modificar_deuda(-15000)
        narrador "Toño gana. Sus fichas se duplican y la deuda baja considerablemente."

        vera "Joaquín era el cerebro. Tu abuelo, el rostro. Juntos montaron un negocio que no era solo un casino. Cuando Joaquín desapareció, Fausto se quedó con todo el peso."

        narrador "Renata, presente, aprieta la mandíbula. Claramente no esperaba que ganara."
    else:
        $ quitar_fichas(fichas)
        $ modificar_deuda(3000)
        narrador "Toño pierde todas las fichas de la jugada."

        vera "Joaquín se fue. Tu abuelo se quedó. Eso es todo lo que te mereces por ahora."

        vera "Y por la comisión de mesa, tres mil más a tu cuenta."

    # --- ESCENA 3.5 — Cierre del Capítulo 3 ---
    scene black with dissolve
    call salir_casino

    renata "Una cosa te voy a decir gratis, Reyes: a Joaquín Lazcano nadie lo ha vuelto a ver en quince años."

    renata "Y a la única persona que sabe dónde está, la tienes sentada en esa mesa cada noche."

    call mostrar_resumen_capitulo(3, "Sangre en la Mesa")

    jump capitulo_04
