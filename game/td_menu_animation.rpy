# ============================================================
# ANIMATED MAIN MENU BACKGROUND
# ============================================================

image td_late_night_loop = Movie(
    play="gui/td_main_menu_loop.webm",
    loop=True,
    start_image="gui/td_main_menu.png",
    image="gui/td_main_menu.png",
    size=(1920, 1080)
)


# ============================================================
# CITY LIGHT LAYERS
# ============================================================

# Nearby house windows.

image td_house_light_mask = Transform(
    "gui/td_city_glow.svg",
    crop=(1120, 270, 120, 85)
)


# Street lamp.

image td_street_light_mask = Transform(
    "gui/td_city_glow.svg",
    crop=(1390, 290, 76, 70)
)


# Distant building windows.

image td_building_light_mask = Transform(
    "gui/td_city_glow.svg",
    crop=(1450, 170, 145, 75)
)


# ============================================================
# DESK LAMP ANIMATION
# ============================================================

transform td_lamp_breathe:

    alpha 0.0

    block:

        pause 3.0

        ease 3.0 alpha 1.00

        pause 0.6

        ease 3.0 alpha 0.0

        pause 1.4

        repeat


# ============================================================
# HOUSE WINDOW LIGHTS
# ============================================================

transform td_house_light_animation:

    alpha 0.0

    block:

        pause 2.0

        ease 0.8 alpha 0.90

        pause 1.8

        ease 1.0 alpha 0.0

        pause 2.4

        repeat


# ============================================================
# STREET LIGHT ANIMATION
# ============================================================

transform td_street_light_animation:

    alpha 0.0

    block:

        pause 3.0

        ease 1.2 alpha 0.65

        pause 0.7

        ease 1.4 alpha 0.0

        pause 2.0

        repeat


# ============================================================
# DISTANT BUILDING LIGHTS
# ============================================================

transform td_building_light_animation:

    alpha 0.0

    block:

        pause 1.0

        ease 0.8 alpha 0.85

        pause 1.5

        ease 1.0 alpha 0.15

        pause 0.5

        ease 1.2 alpha 0.70

        pause 1.0

        ease 1.0 alpha 0.0

        pause 2.5

        repeat


# ============================================================
# MAIN MENU AMBIENT SCREEN
# ============================================================

screen td_menu_ambient():

    # Original video:
    # Coffee steam, laptop cursor and programming lines.

    add "td_late_night_loop"


    # --------------------------------------------------------
    # DESK LAMP AND WARM LIGHT REFLECTION
    # --------------------------------------------------------

    add "gui/td_lamp_glow.svg":

        xpos 0
        ypos 0

        at td_lamp_breathe


    # --------------------------------------------------------
    # HOUSE WINDOW LIGHTS
    # --------------------------------------------------------

    add "td_house_light_mask":

        xpos 1120
        ypos 270

        at td_house_light_animation


    # --------------------------------------------------------
    # STREET LIGHT
    # --------------------------------------------------------

    add "td_street_light_mask":

        xpos 1390
        ypos 290

        at td_street_light_animation


    # --------------------------------------------------------
    # DISTANT BUILDING LIGHTS
    # --------------------------------------------------------

    add "td_building_light_mask":

        xpos 1450
        ypos 170

        at td_building_light_animation