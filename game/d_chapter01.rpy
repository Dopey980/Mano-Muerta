# =============================================================================
# FONDO
# =============================================================================
image fondo = Transform(
    "images/fondo.png",
    fit="cover"
)

# =============================================================================
# CAPÍTULO 1 — "LA HERENCIA"
# =============================================================================

label capitulo_01:

    scene black with fade
    $ en_casino = False
    $ prestamo_mauro = False

    centered "{size=+10}CAPÍTULO 1{/size}\n{size=+4}La Herencia{/size}"

    # --- ESCENA 1.1 — Velorio / Casa de Toño ---
    scene black
    narrador "Casa de Toño. Interior, noche. El velorio terminó hace horas."

    chela "¿Vas a abrirla o la vas a mirar toda la noche?"

    toño "No sé qué hay adentro. No sé si quiero saberlo."

    narrador "Toño abre la caja: recortes de periódico, fichas de casino viejas, y una carta sin abrir dirigida a él."

    toño "\"Si estás leyendo esto, es porque ya fui a cobrar yo la cuenta que no pude pagar. Perdóname, Tonito. No dejes que la paguen ustedes.\""

    chela "¿Qué cuenta?"

    toño "Nada. Cosas del viejo."

    $ recibir_plata(3000)
    call notif_inventario("Has recibido $3.000 — ahorros familiares + venta de la moto de Don Fausto.")

    # --- ESCENA 1.2 — Entrada de El Tahúr ---
    scene black with dissolve
    narrador "Calle. Entrada de \"El Tahúr\". Exterior, noche."

    narrador "Una puerta sin nombre. Un hombre enorme custodia el acceso. Toño muestra la carta del abuelo."

    guardia "Reyes. Te estaban esperando."

    narrador "Puertas. Pasillo. El ruido del casino sube de golpe: fichas, risas, música baja."

    call entrar_casino

    # --- ESCENA 1.3 — Salón principal ---
    scene fondo
    narrador "Salón principal de \"El Tahúr\"."

    mauro "Así que tú eres el nieto. Te pareces a él cuando tenía tu edad. Lástima que no heredaste su suerte."

    toño "Heredé su deuda, eso seguro."

    mauro "Ochenta mil. Vera no perdona ni un peso. Pero tampoco mata a quien juega limpio. Eso ya es algo."

    narrador "Al fondo del salón, Vera Lazcano observa sin acercarse todavía."

    mauro "Esa es la dueña. No la mires mucho. No le gusta que la miren mucho."

    # --- ESCENA 1.4 — Primera mesa: Blackjack ---
    scene fondo with dissolve
    narrador "Toño se sienta en la mesa de blackjack."

    mauro "Reglas de la casa: el dealer planta en 17. Doble solo en las primeras dos cartas. Y aquí no se hacen preguntas sobre de dónde sale el dinero de nadie."

    call menu_cambiar_fichas

    narrador "Se juegan un par de manos. La tensión crece con cada carta."

    if fichas >= 200:
        $ quitar_fichas(50)
        narrador "Pierde cincuenta fichas en una mano rápida. Recupera treinta en la siguiente."
        $ agregar_fichas(30)

    mauro "Esta es la última mano antes del cierre de la noche, Reyes. Lo que apuestes aquí, lo apuestas en serio."

    $ apuesta_actual = min(fichas, max(apuesta_actual, 100))

    # QTE #1 — Blackjack
    call ejecutar_qte(
        "TODO O NADA — Blackjack",
        "Pedir carta o plantarse. Las miradas están sobre ti.",
        3.5,
        0.38,
        0.52,
    )
    $ qte1_exito = _return

    if qte1_exito:
        $ ganancia = apuesta_actual
        $ agregar_fichas(ganancia)
        narrador "Toño gana la mano. Recupera el doble de fichas apostadas."
        mauro "Bien jugado, Reyes."
        narrador "Vera, desde el fondo, por primera vez sonríe apenas."
    else:
        $ quitar_fichas(apuesta_actual)
        narrador "Toño se pasa de 21. Pierde todas las fichas apostadas en esa mano."
        mauro "Tranquilo. La primera siempre escuece más de la cuenta."

    # --- ESCENA 1.5 — Cierre del Capítulo 1 ---
    scene black with dissolve

    vera "Antonio Reyes. Tu abuelo me debía ochenta mil dólares y treinta años de intereses que decidí no cobrarle en vida porque, francamente, me daba pena. A ti no me da pena."

    vera "Tienes cuatro semanas. Una noche por semana, en esta mesa. Lo que no recuperes jugando, lo recuperamos de otra forma."

    toño "¿Y si gano todo antes?"

    vera "Entonces serías el primer Reyes en hacerlo."

    narrador "Vera se va sin mirar atrás."

    call salir_casino
    call mostrar_resumen_capitulo(1, "La Herencia")

    jump capitulo_02
