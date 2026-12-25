"""FIRST NIGHT. The shortest possible story: two shots, ten seconds. Copy this file to start your own."""
from kit.stage import *
from kit.rig import *
LENGTH = 10.0
LINES = [('Fisher', 'Every night I row out here.', 1.0), ('Fisher', 'And every night, something looks back.', 5.4)]


def frame(S, t):
    b = beat(t)                                                                  # characters are redrawn 15 times a second
    if t < 5:                                                                    # shot 1: the boat under the moon
        u = t / 5; S.camera((-1 + u, -9.5 + u, 2.2), (0, 10, 3.6), 32); S.light((.95, .92, 1.)); S.night(t, moon_at=(5, 15)); S.sea(t)
        boat(S, t, -1, 0, light=1, mouth=round(S.talk('Fisher', b), 1), gaze=(.4, -.3), smile=.4, blink=1 if 3.2 < b < 3.3 else 0)
    else:                                                                        # shot 2: close, and behind him two eyes come up
        u = (t - 5) / 5; S.camera((.3 - .3 * u, -5.4 + .5 * u, 1.9), (.4, 4, 2.2), 33); S.night(t, moon=0, glitter=0); S.sea(t, extra=(2.2,)); L = boat(S, t, -1.1, 0, light=1, dots=3.6, mouth=round(S.talk('Fisher', b), 1), gaze=(.8 * ramp(b, 8, 8.3), 0), brow=.6 * ramp(b, 8, 8.4), turn=.7 * ramp(b, 8, 8.4))
        S.light((.30, .33, .55), ((L[0], L[1] - .7, L[2]), '#ffb45a', 1.7, 2.6)); snake(S, t, (3.6, -1.2 + 3.4 * ramp(t, 6.2, 8.4)), (5, -5), y=3, size=.42, brow=-.5, gaze=(-.8, .4), lid=.3 - .3 * ramp(b, 8.6, 9.), dots=2.2)
    S.motes('sparks', t, 50); S.fade(ramp(t, 0, .4) * (1 - ramp(t, 9.5, 10)))
