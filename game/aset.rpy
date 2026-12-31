# =========================================================================================================================
# Character Auto Brightness
# =========================================================================================================================
# Brightness lives inside each portrait. Speaking never re-shows or repositions a sprite.
default prtr_speaker = None
default prtr_previous_speaker = None
default prtr_light_started = 0.0

init python:
    import time as prtr_clock

    # Explicit callbacks: the character identity no longer depends on callback kwargs.
    def atur_cahaya(event, speaker=None, **kwargs):
        if event not in ("begin", "show"):
            return
        if getattr(renpy.store, "prtr_speaker", None) != speaker:
            renpy.store.prtr_previous_speaker = getattr(renpy.store, "prtr_speaker", None)
            renpy.store.prtr_speaker = speaker
            renpy.store.prtr_light_started = prtr_clock.monotonic()

    def prtr_say_coder(event, **kwargs):
        atur_cahaya(event, "coder")

    def prtr_say_designer(event, **kwargs):
        atur_cahaya(event, "designer")

    def prtr_say_anomaly(event, **kwargs):
        atur_cahaya(event, "anomaly")

    def prtr_say_dosen(event, **kwargs):
        atur_cahaya(event, "dosen")

    def prtr_say_narrator(event, **kwargs):
        atur_cahaya(event, None)

    # Eight brightness steps; current dialogue is re-evaluated at every interaction.
    # Normal+slightly lit speaker, dimmed listener. The portrait geometry never changes.
    def prtr_light_level(tag):
        speaker = getattr(renpy.store, "prtr_speaker", None)
        previous = getattr(renpy.store, "prtr_previous_speaker", None)
        started = getattr(renpy.store, "prtr_light_started", 0.0)
        elapsed = prtr_clock.monotonic() - started
        if elapsed < 0.0:
            elapsed = 1.0
        target = 8 if speaker == tag else 0
        initial = 8 if previous == tag else 0
        t = min(1.0, elapsed / 0.16)
        level = int(round(initial + (target - initial) * t))
        return level, 0.02 if t < 1.0 and initial != target else None

    def prtr_light_display(st, at, tag, variants):
        level, redraw = prtr_light_level(tag)
        return variants[level], redraw

    def prtr_portrait(path, scale, tag):
        # Keep the source file and scale identical in all lighting variants.
        # DynamicDisplayable refreshes at each dialogue interaction, unlike a
        # previously cached static Transform. No renpy.show or positional changes.
        variants = tuple(
            Transform(path, zoom=scale, matrixcolor=BrightnessMatrix(-0.32 + 0.40 * i / 8.0))
            for i in range(9)
        )
        return DynamicDisplayable(prtr_light_display, tag, variants)

    # Retain old function names for compatibility with already-created transforms.
    def prtr_light(trans, st, at, tag):
        level, redraw = prtr_light_level(tag)
        trans.matrixcolor = BrightnessMatrix(-0.32 + 0.40 * level / 8.0)
        return 0.03

    def prtr_light_coder(trans, st, at):
        return prtr_light(trans, st, at, "coder")

    def prtr_light_designer(trans, st, at):
        return prtr_light(trans, st, at, "designer")

    def prtr_light_anomaly(trans, st, at):
        return prtr_light(trans, st, at, "anomaly")

    def prtr_light_dosen(trans, st, at):
        return prtr_light(trans, st, at, "dosen")

# =========================================================================================================================
# Define Character
# =========================================================================================================================
define coder = Character(
    "Luuk",
    image="coder",
    callback=prtr_say_coder
)

define designer = Character(
    "Jane",
    callback=prtr_say_designer
)

define anomaly = Character(
    "Adrian",
    callback=prtr_say_anomaly
)

define dosen = Character(
    "Dosen",
    callback=prtr_say_dosen
)

define narrator = Character(
    None,
    callback=prtr_say_narrator
)

# =========================================================================================================================
# Image Char Assets
# =========================================================================================================================
image coder = prtr_portrait("images/Karakter/The Coder/thecoder.png", 0.58, "coder")
image designer = prtr_portrait("images/Karakter/The Designer/thedesigner.png", 0.58, "designer")
image dosen = prtr_portrait("images/Karakter/Dosen/dos.png", 0.7, "dosen")
image anomaly = prtr_portrait("images/Karakter/The-Anomaly/ano.png", 0.7, "anomaly")

# Portrait untuk Prolog–Chapter 10. Definisi lama dipertahankan untuk kompatibilitas.
image anomaly prtr_annoyed = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Expressions/adrian_annoyed.png", 0.54, "anomaly")
image anomaly prtr_checking_phone = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Poses/adrian_checking_phone.png", 0.54, "anomaly")
image anomaly prtr_confused = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Expressions/adrian_confused.png", 0.54, "anomaly")
image anomaly prtr_formal = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Formal/adrian_formal_neutral.png", 0.54, "anomaly")
image anomaly prtr_formal_adjusting_cuff = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Formal/adrian_formal_adjusting_cuff.png", 0.54, "anomaly")
image anomaly prtr_formal_explaining = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Formal/adrian_formal_explaining.png", 0.54, "anomaly")
image anomaly prtr_formal_hands_in_pockets = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Formal/adrian_formal_hands_in_pockets.png", 0.54, "anomaly")
image anomaly prtr_hands_in_pockets = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Poses/adrian_hands_in_pockets.png", 0.54, "anomaly")
image anomaly prtr_happy = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Expressions/adrian_happy.png", 0.54, "anomaly")
image anomaly prtr_home = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Home/adrian_home_neutral.png", 0.54, "anomaly")
image anomaly prtr_home_drinking = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Home/adrian_home_drinking.png", 0.54, "anomaly")
image anomaly prtr_home_phone = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Home/adrian_home_phone.png", 0.54, "anomaly")
image anomaly prtr_home_stretching = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Home/adrian_home_stretching.png", 0.54, "anomaly")
image anomaly prtr_neutral = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Expressions/adrian_neutral.png", 0.54, "anomaly")
image anomaly prtr_outdoor = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Outdoor/adrian_outdoor_neutral.png", 0.54, "anomaly")
image anomaly prtr_outdoor_backpack = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Outdoor/adrian_outdoor_backpack.png", 0.54, "anomaly")
image anomaly prtr_outdoor_pockets = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Outdoor/adrian_outdoor_pockets.png", 0.54, "anomaly")
image anomaly prtr_outdoor_walking = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Outdoor/adrian_outdoor_walking.png", 0.54, "anomaly")
image anomaly prtr_sad = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Expressions/adrian_sad.png", 0.54, "anomaly")
image anomaly prtr_scratching_head = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Poses/adrian_scratching_head.png", 0.54, "anomaly")
image anomaly prtr_serious = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Expressions/adrian_serious.png", 0.54, "anomaly")
image anomaly prtr_shrugging = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Poses/adrian_shrugging.png", 0.54, "anomaly")
image anomaly prtr_smirk = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Expressions/adrian_smirk.png", 0.54, "anomaly")
image anomaly prtr_surprised = prtr_portrait("images/karakter ( prtr )/Adrian/Adrian_Expressions/adrian_surprised.png", 0.54, "anomaly")
image coder prtr_angry = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Expressions/luuk_angry.png", 0.54, "coder")
image coder prtr_arms_crossed = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Poses/luuk_arms_crossed.png", 0.54, "coder")
image coder prtr_checking_phone = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Poses/luuk_checking_phone.png", 0.54, "coder")
image coder prtr_embarrassed = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Expressions/luuk_embarrassed.png", 0.54, "coder")
image coder prtr_explaining = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Poses/luuk_explaining.png", 0.54, "coder")
image coder prtr_formal = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Formal/luuk_formal_neutral.png", 0.54, "coder")
image coder prtr_formal_arms_crossed = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Formal/luuk_formal_arms_crossed.png", 0.54, "coder")
image coder prtr_formal_holding_tablet = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Formal/luuk_formal_holding_tablet.png", 0.54, "coder")
image coder prtr_formal_presenting = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Formal/luuk_formal_presenting.png", 0.54, "coder")
image coder prtr_hands_in_pockets = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Poses/luuk_hands_in_pockets.png", 0.54, "coder")
image coder prtr_happy = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Expressions/luuk_happy.png", 0.54, "coder")
image coder prtr_home = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Home/luuk_home_neutral.png", 0.54, "coder")
image coder prtr_home_coffee = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Home/luuk_home_coffee.png", 0.54, "coder")
image coder prtr_home_holding_laptop = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Home/luuk_home_holding_laptop.png", 0.54, "coder")
image coder prtr_home_relaxed = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Home/luuk_home_relaxed.png", 0.54, "coder")
image coder prtr_neutral = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Expressions/luuk_neutral.png", 0.54, "coder")
image coder prtr_outdoor = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Outdoor/luuk_outdoor_neutral.png", 0.54, "coder")
image coder prtr_outdoor_checking_phone = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Outdoor/luuk_outdoor_checking_phone.png", 0.54, "coder")
image coder prtr_outdoor_hands_in_pockets = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Outdoor/luuk_outdoor_hands_in_pockets.png", 0.54, "coder")
image coder prtr_outdoor_walking = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Outdoor/luuk_outdoor_walking.png", 0.54, "coder")
image coder prtr_sad = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Expressions/luuk_sad.png", 0.54, "coder")
image coder prtr_stressed = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Expressions/luuk_stressed.png", 0.54, "coder")
image coder prtr_surprised = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Expressions/luuk_surprised.png", 0.54, "coder")
image coder prtr_thinking = prtr_portrait("images/karakter ( prtr )/Luuk/Luuk_Expressions/luuk_thinking.png", 0.54, "coder")
image designer prtr_angry = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Expressions/jane_angry.png", 0.54, "designer")
image designer prtr_arms_crossed = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Poses/jane_arms_crossed.png", 0.54, "designer")
image designer prtr_drawing_tablet = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Poses/jane_drawing_tablet.png", 0.54, "designer")
image designer prtr_explaining = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Poses/jane_explaining.png", 0.54, "designer")
image designer prtr_formal = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Formal/jane_formal_neutral.png", 0.54, "designer")
image designer prtr_formal_arms_crossed = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Formal/jane_formal_arms_crossed.png", 0.54, "designer")
image designer prtr_formal_holding_portfolio = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Formal/jane_formal_holding_portfolio.png", 0.54, "designer")
image designer prtr_formal_presenting = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Formal/jane_formal_presenting.png", 0.54, "designer")
image designer prtr_hand_on_hip = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Poses/jane_hand_on_hip.png", 0.54, "designer")
image designer prtr_happy = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Expressions/jane_happy.png", 0.54, "designer")
image designer prtr_home = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Home/jane_home_neutral.png", 0.54, "designer")
image designer prtr_home_coffee = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Home/jane_home_coffee.png", 0.54, "designer")
image designer prtr_home_relaxed = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Home/jane_home_relaxed.png", 0.54, "designer")
image designer prtr_home_sketching = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Home/jane_home_sketching.png", 0.54, "designer")
image designer prtr_neutral = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Expressions/jane_neutral.png", 0.54, "designer")
image designer prtr_outdoor = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Outdoor/jane_outdoor_neutral.png", 0.54, "designer")
image designer prtr_outdoor_checking_phone = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Outdoor/jane_outdoor_checking_phone.png", 0.54, "designer")
image designer prtr_outdoor_holding_camera = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Outdoor/jane_outdoor_holding_camera.png", 0.54, "designer")
image designer prtr_outdoor_walking = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Outdoor/jane_outdoor_walking.png", 0.54, "designer")
image designer prtr_sad = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Expressions/jane_sad.png", 0.54, "designer")
image designer prtr_skeptical = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Expressions/jane_skeptical.png", 0.54, "designer")
image designer prtr_stressed = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Expressions/jane_stressed.png", 0.54, "designer")
image designer prtr_surprised = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Expressions/jane_surprised.png", 0.54, "designer")
image designer prtr_thinking = prtr_portrait("images/karakter ( prtr )/Jane/Jane_Expressions/jane_thinking.png", 0.54, "designer")
image dosen prtr_arms_crossed = prtr_portrait("images/karakter ( prtr )/Dosen/Dosen_Poses/dosen_arms_crossed.png", 0.54, "dosen")
image dosen prtr_explaining = prtr_portrait("images/karakter ( prtr )/Dosen/Dosen_Poses/dosen_explaining.png", 0.54, "dosen")
image dosen prtr_formal_evaluating = prtr_portrait("images/karakter ( prtr )/Dosen/Dosen_Formal/dosen_formal_evaluating.png", 0.54, "dosen")
image dosen prtr_formal_greeting = prtr_portrait("images/karakter ( prtr )/Dosen/Dosen_Formal/dosen_formal_greeting.png", 0.54, "dosen")
image dosen prtr_formal_reading_notes = prtr_portrait("images/karakter ( prtr )/Dosen/Dosen_Formal/dosen_formal_reading_notes.png", 0.54, "dosen")
image dosen prtr_holding_folder = prtr_portrait("images/karakter ( prtr )/Dosen/Dosen_Poses/dosen_holding_folder.png", 0.54, "dosen")
image dosen prtr_neutral = prtr_portrait("images/karakter ( prtr )/Dosen/Dosen_Expressions/dosen_neutral.png", 0.54, "dosen")
image dosen prtr_pointing = prtr_portrait("images/karakter ( prtr )/Dosen/Dosen_Poses/dosen_pointing.png", 0.54, "dosen")
image dosen prtr_thinking = prtr_portrait("images/karakter ( prtr )/Dosen/Dosen_Poses/dosen_thinking.png", 0.54, "dosen")

# =========================================================================================================================
# Image Background Assets
# =========================================================================================================================
image bg_kelas = Transform(
    "images/bg/kelas.jpg",
    xysize=(1920, 1080),
    fit="cover"
)
image kantin = Transform(
    "images/bg/kantin-kampus.jpg",
    xysize=(1920, 1080),
    fit="cover"
)

# =========================================================================================================================
# KECERAHAN KARAKTER
# =========================================================================================================================
transform ngomong:
    ease 0.2 matrixcolor BrightnessMatrix(0.0)          # Karakter sedang berbicara (terang)

transform diam:
    ease 0.2 matrixcolor BrightnessMatrix(-0.35)        # Karakter tidak berbicara (gelap)

# Reaksi singkat Luuk saat tekanan memuncak, tanpa mengubah posisi atau pakaian.
transform prtr_left_3:
    xanchor 0.5
    xpos 0.20
    yalign 1.0

transform prtr_tension:
    xoffset 0
    linear 0.08 xoffset -5
    linear 0.08 xoffset 5
    linear 0.08 xoffset -3
    linear 0.08 xoffset 0

# =========================================================================================================================
# ANIMASI 1 KARAKTER
# =========================================================================================================================
transform char_center:
    xanchor 0.5
    xpos 0.50
    yalign 1.0                                      # Langsung muncul di tengah

transform enter_center_left:
    xanchor 0.5
    xpos -0.30
    yalign 1.0
    ease 0.6 xpos 0.50                              # Masuk dari kiri menuju tengah

transform enter_center_right:
    xanchor 0.5
    xpos 1.30
    yalign 1.0
    ease 0.6 xpos 0.50                              # Masuk dari kanan menuju tengah

transform exit_left:
    ease 0.6 xpos -0.30                             # Keluar ke kiri

transform exit_right:
    ease 0.6 xpos 1.30                              # Keluar ke kanan


# =========================================================================================================================
# ANIMASI 2 KARAKTER
# =========================================================================================================================
transform move_left:
    ease 0.6 xpos 0.30                              # Karakter bergeser ke kiri

transform move_right:
    ease 0.6 xpos 0.70                              # Karakter bergeser ke kanan

transform enter_left:
    xanchor 0.5
    xpos -0.30
    yalign 1.0
    ease 0.6 xpos 0.30                              # Karakter kedua masuk dari kiri

transform enter_right:
    xanchor 0.5
    xpos 1.30
    yalign 1.0
    ease 0.6 xpos 0.70                              # Karakter kedua masuk dari kanan

transform back_center:
    ease 0.6 xpos 0.50                              # Karakter yang tersisa kembali ke tengah

transform posisi_kiri_2:
    xanchor 0.5
    xpos 0.30
    yalign 1.0                                      # Langsung muncul di kiri

transform posisi_kanan_2:
    xanchor 0.5
    xpos 0.70
    yalign 1.0                                      # Langsung muncul di kanan

# =======================================================================================================================
# ANIMASI 3 KARAKTER
# =======================================================================================================================
transform kiri_3:
    xanchor 0.5
    yalign 1.0
    ease 0.6 xpos 0.20                              # Geser ke posisi kiri

transform tengah_3:
    xanchor 0.5
    yalign 1.0
    ease 0.6 xpos 0.50                              # Geser ke posisi tengah

transform kanan_3:
    xanchor 0.5
    yalign 1.0
    ease 0.6 xpos 0.80                              # Geser ke posisi kanan

transform masuk_kiri_3:
    xanchor 0.5
    xpos -0.30
    yalign 1.0
    ease 0.6 xpos 0.20                              # Karakter ketiga masuk dari kiri

transform masuk_kanan_3:
    xanchor 0.5
    xpos 1.30
    yalign 1.0
    ease 0.6 xpos 0.80                              # Karakter ketiga masuk dari kanan

# ====================================================================================================================
# TITLE CARD PROLOG
# ====================================================================================================================
transform title_fade:
    alpha 0.0
    ease 1.5 alpha 1.0

transform title_disappear:
    ease 1.0 alpha 0.0

image title_90_days = Text(
    "90 DAYS LEFT",
    size=90,
    color="#FFFFFF",
    bold=True
)

image title_deadliners = Text(
    "THE DEADLINERS",
    size=85,
    color="#FFFFFF",
    bold=True
)

# =====================================================================
# PRTR STAGING: static pose, explicit travel, and remote camera framing.
# Each movement is given its actual start and destination; a later pose
# always uses a static slot and cannot replay the previous entrance.
# =====================================================================
transform prtr_stage(x):
    xanchor 0.5
    yanchor 1.0
    xpos x
    ypos 1.0
    xoffset 0
    yoffset 0
    zoom 1.0
    alpha 1.0
    matrixcolor BrightnessMatrix(0.0)

transform prtr_travel(start, finish):
    xanchor 0.5
    yanchor 1.0
    xpos start
    ypos 1.0
    xoffset 0
    yoffset 0
    zoom 1.0
    alpha 1.0
    matrixcolor BrightnessMatrix(0.0)
    ease 0.6 xpos finish

transform prtr_camera(x, y, z):
    xanchor 0.5
    yanchor 1.0
    xpos x
    ypos y
    xoffset 0
    yoffset 0
    zoom z
    alpha 1.0
    matrixcolor BrightnessMatrix(0.0)

transform prtr_shake_left:
    xanchor 0.5
    yanchor 1.0
    xpos 0.30
    ypos 1.0
    zoom 1.0
    xoffset 0
    yoffset 0
    alpha 1.0
    matrixcolor BrightnessMatrix(0.0)
    linear 0.08 xoffset -5
    linear 0.08 xoffset 5
    linear 0.08 xoffset -3
    linear 0.08 xoffset 0

# The remote portrait is a call UI, not a second person in Luuk's room.
image prtr_voice_panel = Composite(
    (1920, 1080),
    (1150, 275), Solid("#0D1925E8", xysize=(420, 488)),
    (1152, 277), Solid("#203445", xysize=(416, 484)),
    (1173, 295), Text("PANGGILAN SUARA  |  JANE", size=24, color="#E2EDF5")
)

# Meeting gallery leaves space for the existing upper-right HUD and dialogue box.
# Adrian's fourth participant card stays blank if he does not join.
image prtr_meeting_bg = Composite(
    (1920, 1080),
    (0, 0), Solid("#111B26", xysize=(1920, 1080)),
    (50, 88), Text("PRESENTASI ONLINE  |  Museum Arunika", size=38, color="#E5EDF3"),
    (50, 155), Solid("#2B3E50", xysize=(365, 612)),
    (445, 155), Solid("#2B3E50", xysize=(365, 612)),
    (840, 155), Solid("#2B3E50", xysize=(365, 612)),
    (1235, 155), Solid("#192634", xysize=(365, 612)),
    (65, 171), Text("Luuk", size=28, color="#E5EDF3"),
    (460, 171), Text("Jane", size=28, color="#E5EDF3"),
    (855, 171), Text("Dosen", size=28, color="#E5EDF3")
)

image prtr_meeting_adrian_name = Composite(
    (1920, 1080),
    (1250, 171), Text("Adrian", size=28, color="#E5EDF3")
)
