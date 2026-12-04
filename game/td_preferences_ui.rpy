# The Deadliners - Preferences slider UI (Update 2)
# Dedicated styles: no changes to HUD, scrollbars or other menus.

style td_pref_bar is bar:
    xsize 525
    ysize 32
    bar_vertical False
    bar_invert False
    bar_resizing True
    left_gutter 12
    right_gutter 12
    left_bar Frame("gui/td_preferences/fill.png", 4, 0)
    right_bar Frame("gui/td_preferences/track.png", 4, 0)
    hover_left_bar Frame("gui/td_preferences/fill_hover.png", 4, 0)
    hover_right_bar Frame("gui/td_preferences/track_hover.png", 4, 0)
    thumb "gui/td_preferences/thumb.png"
    hover_thumb "gui/td_preferences/thumb_hover.png"
    thumb_shadow None
    thumb_offset 12
    thumb_align 0.5

style td_pref_bar:
    variant "small"
    xsize 900

style td_pref_control is vbox:
    spacing 4

style td_pref_caption is gui_text:
    font gui.interface_text_font
    size 28
    color "#F1F3F5"
    outlines []

style td_pref_readout is td_pref_caption:
    size 23
    color "#9DBBD1"

screen td_preference_slider(caption, pref_name, mixer=None):

    $ control_width = 900 if renpy.variant("small") else 525

    vbox:
        style "td_pref_control"
        xsize control_width

        fixed:
            xsize control_width
            ysize 38

            text caption:
                style "td_pref_caption"
                xalign 0.0
                yalign 0.5

            if mixer is not None:
                text ("%d%%" % round(preferences.get_mixer(mixer) * 100)):
                    style "td_pref_readout"
                    xalign 1.0
                    yalign 0.5

            elif pref_name == "text speed":
                text (_("Instant") if preferences.text_cps == 0 else "%d CPS" % preferences.text_cps):
                    style "td_pref_readout"
                    xalign 1.0
                    yalign 0.5

        bar:
            value Preference(pref_name)
            style "td_pref_bar"
            xsize control_width

        null height 8
