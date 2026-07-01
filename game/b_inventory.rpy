# =============================================================================
# LA ÚLTIMA MANO — Sistema de inventario y HUD
# =============================================================================

init python:
    config.overlay_screens.append("hud_inventario")

screen hud_inventario():
    zorder 90

    if mostrar_hud and (en_casino or plata > 0 or fichas > 0 or deuda_total < 80000):
        frame:
            style "hud_frame"
            xalign 1.0
            yalign 0.0
            xoffset -15
            yoffset 15

            vbox:
                spacing 4
                text "PLATA: [formato_dinero(plata)]" style "hud_text"
                text "FICHAS: [fichas]" style "hud_text"
                if en_casino:
                    text "DEUDA: [formato_dinero(deuda_total)]" style "hud_deuda"


screen notificacion_inventario(mensaje):
    zorder 200
    modal False

    frame at notify_appear:
        style "notify_inv_frame"
        text "[mensaje!tq]" style "notify_inv_text"

    timer 3.5 action Hide("notificacion_inventario")


screen resumen_capitulo(numero, titulo):

    modal True
    zorder 300

    add Solid("#000000cc")

    frame:
        style "resumen_frame"
        xalign 0.5
        yalign 0.5

        vbox:
            spacing 20
            xalign 0.5

            text "FIN — CAPÍTULO [numero]" style "resumen_titulo" xalign 0.5
            text "[titulo]" style "resumen_subtitulo" xalign 0.5

            null height 10

            hbox:
                spacing 40
                xalign 0.5
                vbox:
                    text "Plata" style "resumen_label"
                    text "[formato_dinero(plata)]" style "resumen_valor"
                vbox:
                    text "Fichas" style "resumen_label"
                    text "[fichas]" style "resumen_valor"
                vbox:
                    text "Deuda total" style "resumen_label"
                    text "[formato_dinero(deuda_total)]" style "resumen_deuda"

            null height 10

            textbutton "Continuar" action Return() xalign 0.5


style hud_frame:
    background Frame(Solid("#1a1a2ecc"), 10, 10, 10, 10)
    padding (16, 12)

style hud_text:
    size 18
    color "#e0e0e0"
    font gui.interface_text_font

style hud_deuda:
    size 18
    color "#e63946"
    font gui.interface_text_font

style notify_inv_frame:
    background Frame(Solid("#2d2d44ee"), 8, 8, 8, 8)
    padding (20, 14)
    xalign 0.5
    yalign 0.15

style notify_inv_text:
    size 20
    color "#c8a96e"
    textalign 0.5

style resumen_frame:
    background Frame(Solid("#1a1a2e"), 15, 15, 15, 15)
    padding (50, 40)
    xsize 600

style resumen_titulo:
    size 28
    color "#c8a96e"
    bold True

style resumen_subtitulo:
    size 22
    color "#a8dadc"
    italic True

style resumen_label:
    size 16
    color "#888888"
    xalign 0.5

style resumen_valor:
    size 24
    color "#e0e0e0"
    xalign 0.5

style resumen_deuda:
    size 24
    color "#e63946"
    xalign 0.5


# --- Labels de utilidad para inventario ---

label notif_inventario(mensaje):
    show screen notificacion_inventario(mensaje)
    $ renpy.pause(2.5, hard=True)
    hide screen notificacion_inventario
    return

label entrar_casino:
    $ en_casino = True
    return

label salir_casino:
    $ reduccion = aplicar_fichas_a_deuda()
    $ en_casino = False
    if reduccion > 0:
        toño "Las fichas de esta noche redujeron la deuda en [formato_dinero(reduccion)]."
    return

label mostrar_resumen_capitulo(numero, titulo):
    call screen resumen_capitulo(numero, titulo)
    return

label menu_cambiar_fichas:
    menu:
        "¿Cuánta plata cambias por fichas?"

        "Poco — $200 (conservador)":
            if cambiar_plata_a_fichas(200):
                $ apuesta_actual = 200
                mauro "Doscientas fichas. Juega con cabeza, Reyes."
            else:
                toño "No tengo suficiente plata."

        "Moderado — $500":
            if cambiar_plata_a_fichas(500):
                $ apuesta_actual = 500
                mauro "Quinientas. Veo que no vienes a mirar."
            else:
                toño "No tengo suficiente plata."

        "Mucho — $1.000 (arriesgado)":
            if cambiar_plata_a_fichas(1000):
                $ apuesta_actual = 1000
                mauro "Mil fichas de golpe. Tu abuelo también empezaba así."
            else:
                toño "No tengo suficiente plata."

        "Todo lo que tengo":
            if plata > 0:
                $ apuesta_actual = plata
                $ cambiar_plata_a_fichas(plata)
                mauro "Todo o nada desde el principio. Me gusta o me asusta, no sé cuál."
            else:
                toño "No me queda nada."
    return

label menu_prestamo_mauro:
    if prestamo_mauro:
        mauro "Ya te presté una vez esta noche. No puedo hacer más."
        return

    menu:
        mauro "¿Necesitas fichas, Reyes? Te presto doscientas. Pero eso se suma a lo que ya debes."

        "Aceptar el préstamo (+200 fichas, +$5.000 deuda)":
            $ prestamo_mauro_fichas()
            call notif_inventario("Préstamo de Mauro: +200 fichas. Deuda +$5.000.")
            mauro "Piénsalo bien la próxima vez."

        "Rechazar":
            toño "No. Esto ya es suficiente."
    return
