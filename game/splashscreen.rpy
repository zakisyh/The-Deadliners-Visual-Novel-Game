default td_splash_pending_menu = False

define config.end_splash_transition = None


init python:

    import math
    import random
    import io
    import wave
    import array
    import sys


    def td_smooth(v):

        v = max(0.0, min(1.0, v))

        return v * v * (3.0 - 2.0 * v)


    class TDSplashVisual(renpy.Displayable):

        W = 1920
        H = 1080


        def __init__(self, **kwargs):

            super(TDSplashVisual, self).__init__(**kwargs)

            self.solids = {}
            self.texts = {}

            self.mono = (
                "DejaVuSansMono.ttf"
                if renpy.loadable("DejaVuSansMono.ttf")
                else "DejaVuSans.ttf"
            )


        # ====================================================
        # BASIC DRAWING
        # ====================================================

        def box(self, r, x, y, w, h, color):

            if w <= 0 or h <= 0:
                return

            if color not in self.solids:
                self.solids[color] = Solid(color)

            child = renpy.render(
                self.solids[color],
                int(w),
                int(h),
                0,
                0
            )

            r.blit(child, (int(x), int(y)))


        def opacity(self, color, a):

            return color[:7] + (
                "%02x" % int(255 * max(0, min(1, a)))
            )


        def txt(
            self, r, value, x, y, size, color,
            a=1.0, center=False, mono=False
        ):

            if not value or a <= 0:
                return 0

            color = self.opacity(color, a)

            font = self.mono if mono else "DejaVuSans.ttf"

            key = (value, size, color, font)

            if key not in self.texts:

                self.texts[key] = Text(
                    value,
                    size=size,
                    color=color,
                    font=font,
                    outlines=[],
                    bold=(value == "90"),
                    slow=False,
                    substitute=False
                )

            child = renpy.render(
                self.texts[key],
                self.W,
                self.H,
                0,
                0
            )

            w, h = child.get_size()

            r.blit(
                child,
                (
                    int(x - w / 2 if center else x),
                    int(y - h / 2)
                )
            )

            return w


        # ====================================================
        # PROJECT INITIALIZATION
        # ====================================================

        def boot(self, r, t, a=1.0):

            rows = [

                (
                    "> project.initialize()",
                    0.25,
                    "#9DBBD1"
                ),

                (
                    "PROJECT   / MUSEUM ARUNIKA",
                    1.05,
                    "#D5DEE9"
                ),

                (
                    "TEAM      / 03",
                    1.72,
                    "#D5DEE9"
                ),

                (
                    "DEADLINE  / REGISTERED",
                    2.36,
                    "#9DBBD1"
                ),

            ]

            for i, (line, start, color) in enumerate(rows):

                n = int(max(0.0, t-start) * 43)

                text_width = self.txt(
                    r,
                    line[:n],
                    190,
                    340+i*102,
                    62,
                    color,
                    a,
                    mono=True
                )

                if start <= t < start+len(line)/43.0:

                    self.txt(
                        r,
                        "_",
                        190+text_width+4,
                        340+i*102,
                        62,
                        "#9DBBD1",
                        a,
                        mono=True
                    )


        # ====================================================
        # 90 DAYS LEFT
        # ====================================================

        def deadline(
            self, r, a=1.0,
            shift=0, color="#EDF5FC"
        ):

            self.txt(
                r, "90",
                960+shift, 440,
                438, color,
                a, True
            )

            self.txt(
                r,
                "D A Y S   L E F T",
                960+shift, 725,
                55, "#9DBBD1",
                a, True
            )

            self.box(
                r,
                810+shift, 782,
                300, 4,
                self.opacity("#9DBBD1", a)
            )


        # ====================================================
        # ERROR SCREEN
        # ====================================================

        def error(self, r, a=1.0):

            self.box(
                r,
                895, 246,
                130, 5,
                self.opacity("#C67A83", a)
            )

            self.txt(
                r, "500",
                960, 411,
                214, "#E3EAF2",
                a, True
            )

            self.txt(
                r,
                "I N T E R N A L   S E R V E R   E R R O R",
                960, 565,
                45, "#D4E0EF",
                a, True
            )

            self.txt(
                r,
                "Project session interrupted.",
                960, 654,
                49, "#AABBCE",
                a, True
            )

            self.box(
                r,
                645, 745,
                630, 2,
                self.opacity("#394861", a)
            )

            self.txt(
                r,
                "CONNECTION LOST",
                960, 808,
                44, "#D38B93",
                a, True, True
            )


        # ====================================================
        # MAIN ANIMATION TIMELINE
        # ====================================================

        def render(self, width, height, st, at):

            t = st

            r = renpy.Render(self.W, self.H)

            self.box(
                r, 0, 0,
                self.W, self.H,
                "#080C13"
            )


            # PHASE 1: INITIALIZATION

            if t < 3.15:

                self.boot(r, t)


            # PHASE 2: SMOOTH CROSSFADE

            elif t < 4.05:

                p = td_smooth((t-3.15)/0.9)

                self.box(
                    r, 0, 0,
                    self.W, self.H,
                    self.opacity("#101B2C", p)
                )

                self.boot(r, 3.2, 1-p)

                self.deadline(r, p)


            # PHASE 3: DEADLINE AND GLITCH

            elif t < 10.5:

                base = renpy.Render(self.W, self.H)

                self.box(
                    base, 0, 0,
                    self.W, self.H,
                    "#101B2C"
                )

                self.deadline(base)

                r.blit(base, (0, 0))


                if t >= 5.1:

                    gt = min(t, 9.35)

                    p = max(
                        0.0,
                        min(1.0, (gt-5.1)/4.25)
                    )

                    intensity = p*p

                    rng = random.Random(
                        int(gt*12)*7919+173
                    )

                    amp = int(10+175*intensity)


                    if p > 0.36 or rng.random() < 0.35+p*0.65:

                        # RGB DISTORTION

                        self.deadline(
                            r,
                            0.15+0.18*intensity,
                            -amp//5,
                            "#387FC2"
                        )

                        self.deadline(
                            r,
                            0.15+0.18*intensity,
                            amp//4,
                            "#9B5B7B"
                        )


                        # HORIZONTAL GLITCH

                        for i in range(
                            2+int(23*intensity)
                        ):

                            y = rng.randint(280, 800)

                            h = rng.randint(
                                4,
                                int(15+50*intensity)
                            )

                            x = rng.randint(-amp, amp)

                            self.box(
                                r, 0, y,
                                self.W, h,
                                "#101B2C"
                            )

                            r.blit(
                                base.subsurface(
                                    (0, y, self.W, h)
                                ),
                                (x, y)
                            )


                        # DIGITAL FRAGMENTS

                        if p > 0.35:

                            colors = [

                                "#153654",
                                "#245885",
                                "#633D5A",
                                "#122137",
                                "#496F91"

                            ]

                            for i in range(
                                int(54*intensity)
                            ):

                                self.box(

                                    r,

                                    rng.randint(0, 1800),

                                    rng.randint(0, 1070),

                                    rng.randint(
                                        15,
                                        int(100+300*intensity)
                                    ),

                                    rng.randint(
                                        3,
                                        int(9+40*intensity)
                                    ),

                                    rng.choice(colors)

                                )


                # SMOOTH TRANSITION TO ERROR

                if t >= 9.25:

                    a = td_smooth(
                        (t-9.25)/1.05
                    )

                    self.box(
                        r, 0, 0,
                        self.W, self.H,
                        self.opacity("#101B2C", a)
                    )

                    self.error(
                        r,
                        td_smooth((t-9.85)/0.65)
                    )


            # PHASE 4: SYSTEM ERROR

            elif t < 13.05:

                self.box(
                    r, 0, 0,
                    self.W, self.H,
                    "#101B2C"
                )

                self.error(r)


            # PHASE 5: INSTANT POWER OFF

            else:

                self.box(
                    r, 0, 0,
                    self.W, self.H,
                    "#000000"
                )


            if t < 14.6:

                renpy.redraw(self, 1.0/30.0)

            return r


    # ========================================================
    # PROCEDURAL SOUND EFFECTS
    # NO EXTERNAL AUDIO FILE REQUIRED
    # ========================================================

    def td_make_splash_sfx():

        rate = 22050
        duration = 13.05

        rng = random.Random(90)

        samples = array.array("h")


        for i in range(int(rate*duration)):

            t = i / float(rate)

            noise = rng.uniform(-1.0, 1.0)

            s = 0.0


            # COMPUTER TYPING

            if 0.25 <= t < 3.15:

                f = (t-0.25) % 0.075

                if f < 0.016:

                    s = noise * 0.23 * (1-f/0.016)


            # CLOCK TICK

            elif 3.15 <= t < 5.1:

                f = (t-3.15) % 0.75

                if f < 0.035:

                    s = noise * 0.27 * (1-f/0.035)


            # INCREASING GLITCH

            elif 5.1 <= t < 9.35:

                p = min(1.0, (t-5.1)/4.25)

                f = (t-5.1) % 0.12

                s = (

                    noise * (0.035+0.33*p*p)

                    + math.sin(
                        2*math.pi*(83*t+17*t*t)
                    )*0.08*p

                )

                if f > 0.025+0.09*p:

                    s *= 0.16


            # SYSTEM FAILURE

            elif 9.35 <= t < 10.5:

                s = noise * 0.16 * (
                    1-(t-9.35)/1.15
                )


            # LOW ELECTRONIC NOISE

            elif 10.5 <= t < 13.05:

                s = (

                    noise*0.025

                    + math.sin(2*math.pi*55*t)*0.018

                )


            samples.append(

                int(
                    max(-1.0, min(1.0, s))*32767
                )

            )


        if sys.byteorder != "little":

            samples.byteswap()


        buffer = io.BytesIO()


        with wave.open(buffer, "wb") as wav:

            wav.setnchannels(1)

            wav.setsampwidth(2)

            wav.setframerate(rate)

            wav.writeframes(samples.tobytes())


        return AudioData(
            buffer.getvalue(),
            "td_splash.wav"
        )


# ============================================================
# SPLASH SCREEN DISPLAY
# ============================================================

screen td_splash_sequence():

    modal True

    zorder 100

    default td_visual = TDSplashVisual()

    add td_visual

    timer 14.6 action Return()

    key "K_ESCAPE" action Return()


# ============================================================
# AUTOMATIC GAME STARTUP
# ============================================================

label splashscreen:

    scene black

    python:

        try:

            renpy.music.play(
                td_make_splash_sfx(),
                channel="sound",
                loop=False
            )

        except Exception as exc:

            renpy.log(
                "TD splash SFX unavailable: " + str(exc)
            )

    call screen td_splash_sequence

    stop sound fadeout 0.0

    scene black

    $ td_splash_pending_menu = True

    return


# ============================================================
# MAIN MENU BUTTON ENTRANCE
# ============================================================

transform td_splash_button(delay=0.0):

    alpha 0.0

    xoffset -60

    pause delay

    easeout 0.62 alpha 1.0 xoffset 0


# ============================================================
# BLACK SCREEN TO MAIN MENU
# ============================================================

transform td_splash_black_reveal:

    alpha 1.0

    ease 1.55 alpha 0.0