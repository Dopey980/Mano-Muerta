# =============================================================================
# CAPÍTULO 2 — "LAS REGLAS DE LA CASA"
# =============================================================================

label capitulo_02:

    scene black with fade
    $ prestamo_mauro = False

    centered "{size=+10}CAPÍTULO 2{/size}\n{size=+4}Las Reglas de la Casa{/size}"

    # --- ESCENA 2.1 — Casa de Tono (día) ---
    scene black
    narrador "Casa de Tono. Día."

    narrador "Tono revisa las cosas viejas de su abuelo. Encuentra una fotografía: Don Fausto joven, junto a una Vera también joven, y un tercer hombre cuyo rostro está rayado con tinta."

    tono "¿Quién eres tú...?"

    chela "Tono, me estás asustando. ¿De dónde sacaste esa plata que dejaste en la mesa?"

    tono "Es un trabajo nuevo. De las noches."

    chela "No te creo nada."

    menu:
        "¿Qué le dices a Chela?"

        "Mentirle del todo":
            tono "Es un trabajo en un taller de noche. Nada raro."
            $ confianza_chela -= 2
            chela "Mentiroso. Te conozco."

        "Contarle una verdad parcial":
            tono "Estoy pagando una deuda del abuelo. No quiero que te preocupes."
            $ confianza_chela += 1
            chela "¿Una deuda? ¿De cuánto estamos hablando?"

            tono "No es asunto tuyo. Todavía."

    # --- ESCENA 2.2 — Segunda noche, mesa de Póker ---
    scene black with dissolve
    call entrar_casino

    narrador "Segunda noche en \"El Tahúr\". Mesa de póker."

    narrador "Jugadores habituales: un empresario nervioso, una mujer que cuenta cartas mentalmente, y Renata, sentada como jugadora esta vez."

    renata "Reyes. Qué casualidad que el nieto del viejo termine sentado donde yo lo dejé."

    tono "Tú fuiste."

    renata "Yo solo cobro. Él decidió no pagar. Las cuentas, las decide la gente con sus actos, no yo."

    mauro "Aquí se juega, no se pelea. Eso es en la calle."

    # --- ESCENA 2.3 — Partida de Póker ---
    scene black
    narrador "Tono cambia plata por fichas y se sienta en la mesa."

    call menu_cambiar_fichas

    narrador "Varias rondas de póker. Subir, igualar, retirarse."

    if fichas < 150:
        call menu_prestamo_mauro

    narrador "La mano decisiva llega. Renata sube la apuesta de forma agresiva."

    renata "¿Vas a igualar, o vas a hacer lo que hacía tu abuelo y retirarte cuando más cuenta?"

    $ apuesta_actual = min(fichas, 300)

    # QTE #2 — Póker
    call ejecutar_qte(
        "TODO O NADA — Póker",
        "¿Igualas el all-in de Renata? Lee su farol a tiempo.",
        4.0,
        0.36,
        0.50,
    )
    $ qte2_exito = _return

    if qte2_exito:
        $ agregar_fichas(apuesta_actual)
        renata "Disfruta mientras dure, Reyes."
        narrador "Renata se levanta de la mesa furiosa. La mujer que cuenta cartas le hace un gesto de respeto silencioso."
    else:
        $ quitar_fichas(apuesta_actual)
        renata "Igual que él. Sabe perder, eso hay que reconocerlo."

    # --- ESCENA 2.4 — Tras la partida ---
    scene black with dissolve

    mauro "Tu abuelo no perdió esos ochenta mil jugando, Reyes. O no solo jugando. Hubo un socio. Alguien que se fue con la mitad de un negocio y dejó a Fausto con toda la deuda encima."

    tono "¿Quién?"

    mauro "Eso pregúntaselo a Vera. Yo ya hablé más de la cuenta."

    call salir_casino
    call mostrar_resumen_capitulo(2, "Las Reglas de la Casa")

    jump capitulo_03
