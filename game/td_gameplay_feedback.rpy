# ============================================================
# THE DEADLINERS - GAMEPLAY GUIDE & STAT FEEDBACK
# UI only: preserves all original stat formulas and ending logic.
# ============================================================

default td_gameplay_guide_seen = False
default td_notice_serial = 0

init python:
    def td_set_website_progress(new_value, note=None):
        global website_progress, td_notice_serial
        delta = new_value - website_progress
        website_progress = new_value

        if delta != 0 and hud_visible and not renpy.is_skipping():
            td_notice_serial += 1
            renpy.show_screen("td_website_notice", delta, new_value,
                            td_notice_serial, note)

    def td_set_stress_level(new_value):
        global stress_level, td_notice_serial
        delta = new_value - stress_level
        stress_level = new_value

        if delta != 0 and hud_visible and not renpy.is_skipping():
            td_notice_serial += 1
            renpy.show_screen("td_stress_notice", delta, new_value,
                            td_notice_serial)


# ============================================================
# GAMEPLAY GUIDE - displayed once per playthrough
# ============================================================

transform td_guide_appear:
    alpha 0.0
    yoffset 12
    ease 0.25 alpha 1.0 yoffset 0

style td_guide_text is gui_text:
    font gui.interface_text_font
    color "#E3E9EF"
    outlines []
    size 25

style td_guide_continue is button:
    xsize 216
    ysize 58
    padding (18, 10, 18, 10)
    background Solid("#253746")
    hover_background Solid("#365266")
    insensitive_background Solid("#253746")
    foreground None

style td_guide_continue_text is td_guide_text:
    size 23
    bold True
    kerning 2
    color "#F1F3F5"
    hover_color "#FFFFFF"
    xalign 0.5
    yalign 0.5

screen td_gameplay_guide():
    modal True
    zorder 200

    # The story remains visible behind the guide.
    add Solid("#080D16C9")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 920
        padding (40, 32, 40, 32)
        background Solid("#111820")
        at td_guide_appear

        vbox:
            xfill True
            spacing 20

            hbox:
                xfill True
                text "THE DEADLINERS  /  GAMEPLAY GUIDE":
                    style "td_guide_text"
                    size 18
                    color "#9DBBD1"
                    kerning 2
                text "01":
                    style "td_guide_text"
                    size 18
                    color "#A3ADB9"
                    xalign 1.0

            add Solid("#9DBBD1") xysize (46, 3)

            text "Your choices shape the journey.":
                style "td_guide_text"
                size 45
                bold True
                color "#F1F3F5"

            text "Rencana sudah siap. Sekarang waktunya mengerjakan proyek. Perhatikan tiga indikator di pojok kanan atas.":
                style "td_guide_text"
                color "#BFC9D4"
                size 25

            add Solid("#303D4A") xysize (840, 1)

            use td_guide_row("01", "DAYS LEFT", "Waktu yang tersisa sebelum presentasi akhir. Waktu terus berjalan seiring cerita.", "#9DBBD1")
            use td_guide_row("02", "WEBSITE PROGRESS", "Perkembangan pengerjaan fitur dan persiapan demo. Progress 100% tidak menjamin semua konten lengkap atau website stabil.", "#9DBBD1")
            use td_guide_row("03", "STRESS", "Tekanan yang dialami Luuk. Stress tinggi dapat mengurangi efektivitas pengerjaan proyek.", "#CB806E")

            add Solid("#303D4A") xysize (840, 1)

            hbox:
                xfill True
                yalign 0.5
                text "Pilih sesuai situasi. Jaga keseimbangan.":
                    style "td_guide_text"
                    size 20
                    color "#A3ADB9"
                    yalign 0.5
                textbutton "LANJUT":
                    style "td_guide_continue"
                    xalign 1.0
                    action Return(True)

    # Do not accidentally open another menu over the guide.
    key "game_menu" action NullAction()

screen td_guide_row(number, heading, body, accent):
    hbox:
        spacing 24
        text number:
            style "td_guide_text"
            size 23
            bold True
            color accent
            xsize 46
        vbox:
            xsize 770
            spacing 5
            text heading:
                style "td_guide_text"
                size 21
                bold True
                kerning 1
                color accent
            text body:
                style "td_guide_text"
                size 25


# ============================================================
# STAT TOASTS - independent slots; no extra click required
# ============================================================

transform td_stat_notice_motion:
    alpha 0.0
    xoffset 20
    ease 0.30 alpha 1.0 xoffset 0
    pause 3.8
    ease 0.40 alpha 0.0 xoffset 10

screen td_website_notice(delta, total, serial, note=None):
    zorder 110
    modal False

    if hud_visible and not main_menu:
        use td_stat_notice_card("WEBSITE", delta, total, note or ("Proyek berkembang" if delta > 0 else "Progress berkurang"), 270, serial, delta > 0)

    timer 4.6 action Hide("td_website_notice") id ("td_website_timer_%d" % serial)

screen td_stress_notice(delta, total, serial):
    zorder 110
    modal False

    if hud_visible and not main_menu:
        use td_stat_notice_card("STRESS", delta, total, "Tekanan berkurang" if delta < 0 else "Tekanan bertambah", 360, serial, delta < 0)

    timer 4.6 action Hide("td_stress_notice") id ("td_stress_timer_%d" % serial)

screen td_stat_notice_card(heading, delta, total, note, top, serial, positive):
    $ accent = "#91C3AD" if positive else "#E0A08F"

    frame:
        id ("td_stat_card_%d" % serial)
        xalign 0.985
        ypos top
        xsize 380
        padding (18, 14, 18, 14)
        background Solid("#111820F2")
        at td_stat_notice_motion

        hbox:
            spacing 14
            add Solid(accent) xysize (4, 58)

            vbox:
                spacing 6
                xsize 320

                fixed:
                    xysize (320, 30)

                    text heading:
                        style "td_guide_text"
                        size 17
                        bold True
                        color "#BFC9D4"
                        yalign 0.5

                    text ("%+d%%" % delta):
                        style "td_guide_text"
                        size 28
                        bold True
                        color accent
                        xalign 1.0
                        yalign 0.5

                text note:
                    style "td_guide_text"
                    color "#E3E9EF"
                    size 20
                    xmaximum 320