# ============================================================
# STATISTIK UTAMA
# ============================================================

default website_progress = 0
default stress_level = 0
default days_left = 90
default hud_visible = False


# ============================================================
# POIN ENDING TERSEMBUNYI
# ============================================================
default poin_good = 0
default poin_bad = 0
default poin_true = 0


# ============================================================
# KESTABILAN WEBSITE
# ============================================================
default risiko_demo = 0
default website_stabil = False


# ============================================================
# HASIL AKHIR PERMAINAN
# ============================================================
default hasil_ending = ""
default alasan_bad = ""
default adrian_hadir = False

# Minimal progress website agar memenuhi target proyek.
define TD_MIN_PROGRESS = 85


# ============================================================
# FUNGSI GAMEPLAY
# ============================================================

init python:

    # Menampilkan HUD secara otomatis selama permainan.
    if "deadliners_hud" not in config.overlay_screens:
        config.overlay_screens.append("deadliners_hud")


    # ========================================================
    # EFEKTIVITAS PEKERJAAN BERDASARKAN STRESS
    # ========================================================

    def td_progress(dasar):

        if dasar <= 0:
            return 0

        if stress_level >= 80:
            persen = 60

        elif stress_level >= 65:
            persen = 80

        elif stress_level >= 50:
            persen = 90

        else:
            persen = 100

        return max(1, dasar * persen // 100)


    # ========================================================
    # PENENTUAN ENDING
    # ========================================================

    def td_tentukan_ending(progres, bukti, stabil, good, bad, true):

        # PRIORITAS 1:
        # Website belum mencapai minimal progress.
        if progres < TD_MIN_PROGRESS:
            return ("bad", "progress")

        # PRIORITAS 2:
        # Website memenuhi target, bukti cukup, dan stabil.
        if bukti >= 3 and stabil:
            return ("secret", "")

        # PRIORITAS 3:
        # Bad Points lebih tinggi daripada kedua poin lain.
        if bad > good and bad > true:
            return ("bad", "poin")

        # PRIORITAS 4:
        # True Points lebih tinggi daripada Good Points.
        if true > good:
            return ("true", "")

        # PRIORITAS 5:
        # Good Ending, termasuk kondisi poin seri.
        return ("good", "")


# ============================================================
# HUD DISPLAY
# ============================================================

screen deadliners_hud():

    zorder 100

    if hud_visible:

        frame:

            xalign 0.985
            yalign 0.025

            background Solid("#111820DD")

            xpadding 18
            ypadding 14

            vbox:

                xsize 235
                spacing 11

                # ============================================
                # HEADER
                # ============================================

                hbox:

                    xfill True

                    text "THE DEADLINERS":

                        size 15
                        bold True
                        color "#E5EAF0"

                    null width 10


                # ============================================
                # COUNTDOWN
                # ============================================

                if days_left == 1:

                    text "1 DAY LEFT":

                        size 20
                        bold True
                        color "#F2F4F7"

                else:

                    text "[days_left] DAYS LEFT":

                        size 20
                        bold True
                        color "#F2F4F7"

                null height 2


                # ============================================
                # WEBSITE PROGRESS
                # ============================================

                hbox:

                    xfill True

                    text "WEBSITE":

                        size 13
                        color "#BFC9D4"

                    text "[website_progress]%":

                        size 13
                        bold True
                        color "#E5EAF0"
                        xalign 1.0

                bar:

                    value AnimatedValue(
                        website_progress,
                        100,
                        delay=0.35
                    )

                    xsize 235
                    ysize 9

                    left_bar Solid("#648FAF")
                    right_bar Solid("#303D4A")

                    thumb None

                null height 2


                # ============================================
                # STRESS
                # ============================================

                hbox:

                    xfill True

                    text "STRESS":

                        size 13
                        color "#BFC9D4"

                    text "[stress_level]%":

                        size 13
                        bold True
                        color "#E5EAF0"
                        xalign 1.0

                bar:

                    value AnimatedValue(
                        stress_level,
                        100,
                        delay=0.35
                    )

                    xsize 235
                    ysize 9

                    left_bar Solid("#CB806E")
                    right_bar Solid("#303D4A")

                    thumb None