# =============================================================================
# LA ÚLTIMA MANO — QTE "Todo o Nada"
# =============================================================================

init python:
    class QTEResult(Action):
        def __init__(self, valor):
            self.valor = valor

        def __call__(self):
            renpy.return_statement(self.valor)


screen qte_todo_o_nada(titulo, instruccion="", duracion=4.0, zona_inicio=0.35, zona_fin=0.55):
    """
    QTE de timing: el jugador pulsa Espacio o clic cuando el indicador
    está dentro de la zona de éxito.
    Devuelve True (éxito) o False (fallo).
    """
    modal True
    zorder 400

    default progreso = 0.0
    default resultado = None
    default terminado = False

    add Solid("#000000dd")

    frame:
        style "qte_frame"
        xalign 0.5
        yalign 0.5

        vbox:
            spacing 24
            xalign 0.5
            xsize 700

            text "[titulo]" style "qte_titulo" xalign 0.5
            if instruccion:
                text "[instruccion]" style "qte_instruccion" xalign 0.5

            null height 10

            # Barra de tiempo
            fixed:
                xsize 600
                ysize 40
                xalign 0.5

                # Fondo de la barra
                frame:
                    style "qte_bar_bg"
                    xsize 600
                    ysize 40

                # Zona de éxito
                frame:
                    style "qte_zona_exito"
                    xpos int(600 * zona_inicio)
                    xsize int(600 * (zona_fin - zona_inicio))
                    ysize 40

                # Indicador móvil
                frame:
                    style "qte_indicador"
                    xpos int(600 * min(progreso, 1.0)) - 4
                    ysize 40
                    xsize 8

            text "¡Pulsa ESPACIO o CLIC en el momento justo!" style "qte_hint" xalign 0.5

    # Timer que avanza el indicador
    if not terminado:
        timer 0.016 repeat True action [
            SetScreenVariable("progreso", min(progreso + (0.016 / duracion), 1.0)),
            If(progreso >= 1.0 and not terminado, [
                SetScreenVariable("terminado", True),
                Return(False),
            ]),
        ]

    # Entrada del jugador
    key "K_SPACE" action If(
        not terminado,
        [
            SetScreenVariable("terminado", True),
            If(zona_inicio <= progreso <= zona_fin, Return(True), Return(False)),
        ]
    )

    button:
        xfill True
        yfill True
        background None
        action If(
            not terminado,
            [
                SetScreenVariable("terminado", True),
                If(zona_inicio <= progreso <= zona_fin, Return(True), Return(False)),
            ]
        )


screen qte_ruleta(titulo, color_elegido, duracion=5.0, zona_inicio=0.40, zona_fin=0.52):
    """QTE de ruleta: elegir el momento exacto de la tirada."""
    use qte_todo_o_nada(
        titulo=titulo,
        instruccion="La bola gira... pulsa cuando pase por [color_elegido].",
        duracion=duracion,
        zona_inicio=zona_inicio,
        zona_fin=zona_fin,
    )


screen qte_final_paso1():
    """Primer paso del QTE final: elegir tipo de apuesta."""
    modal True
    zorder 400

    add Solid("#000000dd")

    frame:
        style "qte_frame"
        xalign 0.5
        yalign 0.5

        vbox:
            spacing 20
            xalign 0.5

            text "TODO O NADA — LA ÚLTIMA MANO" style "qte_titulo" xalign 0.5
            text "¿Cómo juegas esta mano final?" style "qte_instruccion" xalign 0.5

            null height 10

            textbutton "Agresiva — todo lo que tengo" action [SetVariable("apuesta_final_tipo", "agresiva"), Return("agresiva")]
            textbutton "Conservadora — arriesgar lo justo" action [SetVariable("apuesta_final_tipo", "conservadora"), Return("conservadora")]


style qte_frame:
    background Frame(Solid("#1a1a2e"), 15, 15, 15, 15)
    padding (40, 35)

style qte_titulo:
    size 26
    color "#e63946"
    bold True
    textalign 0.5

style qte_instruccion:
    size 18
    color "#a8dadc"
    textalign 0.5

style qte_hint:
    size 16
    color "#888888"
    italic True

style qte_bar_bg:
    background Solid("#333344")

style qte_zona_exito:
    background Solid("#2a9d8f88")

style qte_indicador:
    background Solid("#e63946")


# --- Labels de QTE ---

label ejecutar_qte(titulo, instruccion="", duracion=4.0, zona_inicio=0.35, zona_fin=0.55):
    $ _return = renpy.call_screen(
        "qte_todo_o_nada",
        titulo=titulo,
        instruccion=instruccion,
        duracion=duracion,
        zona_inicio=zona_inicio,
        zona_fin=zona_fin,
    )
    return

label ejecutar_qte_ruleta(titulo, color):
    $ _return = renpy.call_screen(
        "qte_ruleta",
        titulo=titulo,
        color_elegido=color,
        duracion=5.0,
        zona_inicio=0.38,
        zona_fin=0.50,
    )
    return

label ejecutar_qte_final():
    $ tipo = renpy.call_screen("qte_final_paso1")

    if tipo == "agresiva":
        $ apuesta_actual = fichas
        $ zona_ini = 0.42
        $ zona_fin = 0.48
        $ dur = 3.5
    else:
        $ apuesta_actual = min(fichas, max(100, fichas // 2))
        $ zona_ini = 0.35
        $ zona_fin = 0.55
        $ dur = 4.5

    call ejecutar_qte(
        "LA ÚLTIMA MANO",
        "Vera, Mauro y Renata observan en silencio. Decide ahora.",
        dur,
        zona_ini,
        zona_fin,
    )
    $ resultado = _return

    if resultado:
        if tipo == "agresiva" and fichas >= deuda_total:
            $ qte_final_resultado = "total"
            $ deuda_total = 0
            $ fichas = 0
        else:
            $ qte_final_resultado = "parcial"
            $ reduccion = min(apuesta_actual * 2, deuda_total)
            $ deuda_total -= reduccion
            $ fichas = max(0, fichas - apuesta_actual)
    else:
        $ qte_final_resultado = "fallo"
        $ quitar_fichas(apuesta_actual)
        $ modificar_deuda(2000)

    return
