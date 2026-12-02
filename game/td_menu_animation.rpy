image td_late_night_loop = Movie(
    play="gui/td_main_menu_loop.webm",
    loop=True,
    start_image="gui/td_main_menu.png",
    image="gui/td_main_menu.png",
    size=(1920, 1080)
)


screen td_menu_ambient():

    add "td_late_night_loop"
