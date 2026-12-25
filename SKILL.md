---
name: legend-kit
description: Make an animated 2D legend in a paper look, long video or Short. Flat paper sheets stand one behind the other in Blender, the camera never stops moving, drawn characters talk. Comes with a night sea, an old fisherman in a boat, a sea serpent, a giant turtle, a village and two finished stories, one at night and one at sunrise. Use when the user wants to tell a legend, a myth, a fable or a bedtime story as an animated video, or asks for paper-cut, storybook or 2D animation made from code.
---

# legend-kit

Everything is code. The browser draws the characters as clean vector shapes, Blender puts those drawings into real depth, lights them and films them. No drawing skills, no After Effects, no image generator.

You write what happens. Claude writes the story file, shows pictures, then renders the film.

## What you need
- **Blender** (free, blender.org). Made with 5.2. It brings its own Python and makes the video too, so nothing else has to be installed.
- **A browser**: Chrome, Edge, Brave or Chromium. It draws in the background, no window opens.
- Blender's program is usually `/Applications/Blender.app/Contents/MacOS/Blender` (macOS), `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe` (Windows) or `blender` (Linux). Below it is called `BLENDER`. If the browser is somewhere unusual, set `BROWSER=/path/to/it`.

Run all commands inside the `legend-kit/` folder. `WORK` is any folder for the results. Use one per story and format (one for wide, one for upright), otherwise the second film overwrites the first.

```
BLENDER --background --factory-startup --python make.py -- stories/hungry_serpent.py WORK --at 7,34,50,76       # a few pictures on one sheet: WORK/sheet.png
BLENDER --background --factory-startup --python voices.py -- stories/first_night.py WORK                         # voices and mouths
BLENDER --background --factory-startup --python make.py -- stories/first_night.py WORK --width 960 --step 2     # quick preview: WORK/film.mp4
BLENDER --background --factory-startup --python make.py -- stories/first_night.py WORK --width 1920             # the finished film
```
For Shorts add `--width 1080 --height 1920`. More options: `--from 10 --to 20`, `--jobs 4`, `--music song.mp3 --music-volume 0.35`. Fixed one shot? `--from 6.5 --to 12.2 --only pictures`, then `--only video` builds the whole film again (without `--only`, `--from/--to` makes a film of just that part). If pictures are missing, the reason is in `WORK/log0.txt`. WORK gets big, about 1.5 GB for 20 seconds, delete it when the film is saved. A finished minute in Full HD takes about 5 to 10 minutes on a fast laptop, longer the first time because everything has to be drawn once. Run long renders in the background.

## How Claude works with this kit
The style is already worked out (rules below) and the tools are finished. So do not study other videos and do not rebuild the engine. Go straight to the story, in this order:

1. **The legend.** If the user has a story, use it. Nothing named? Ask for one sentence, or offer three legends. If they only name a legend, retell it in your own words. Say honestly what is old and what you made up. Never copy another creator's text or characters.
2. **The beats.** Write short sentences the characters say, about one every 3 seconds, one feeling per sentence. A Short is 40 to 60 seconds, a longer story 1 to 3 minutes. Good shape: something strange happens again and again, someone goes and asks why, the answer turns the monster into someone you feel for. Leave a silence before the most important line.
3. **The shot list.** One line per shot: seconds, what we see, where the camera goes. A new picture every 2 to 5 seconds. Never the same framing twice in a row: far, close, from behind, over a shoulder.
4. **Write the story file.** Copy `stories/first_night.py`. Read `stories/hungry_serpent.py` for a night story, `stories/lonely_island.py` for daylight, a new character and wide plus upright in one file. One function per shot.
5. **Voices.** Run `voices.py`. It uses the user's recordings from `WORK/voice/01.wav, 02.mp3 …` or, if there are none, the computer's own voice for timing. It prints how long every line really is. Move the start times until nothing overlaps. The computer speaks with the system's language, so for English on another system choose voices in the story: `VOICES = {'Turtle': 'Moira', 'Girl': 'Samantha'}` (Mac, `say -v '?'` lists them). Tell the user that real voices make the biggest difference.
6. **Pictures first.** Render at least two pictures per shot with `--at`. Open the sheet, then every shot in full size (`WORK/at/`), and write down what is wrong: cut off, floating, hidden, too small, wrong feeling, empty. Fix it and look again, at least two rounds. The first try is never good enough. Then show the sheet to the user.
7. **Preview, then final.** `--width 960 --step 2` for the preview. Check it as a contact sheet too. Render big only when the user is happy.

## The story file
A story has `LENGTH` in seconds, `LINES` (who, text, start) and `frame(S, t)`. `frame` is called for every picture. It says what stands where at second `t`. Whatever is not drawn in a moment is not there, so nothing has to be removed.

x goes right, y goes away from the camera, z goes up, in meters. The sea is at z = 0. A person is about 2.5 m tall at size 1, the boat 3.7 m long. A good two-shot has the camera at y = -7 to -10 with lens 30 to 36, a close-up at y = -3.5 to -5.

| Command | What it does |
|---|---|
| `S.camera(at, look, lens, roll)` | always first. Give it a slow move in every shot |
| `S.light(ambient, lamp, lamp, lamp)` | ambient color (1, 1, 1 = as drawn), up to three lamps `((x, y, z), '#color', strength, radius)`. Moonlit `(.95, .92, 1)`, dark `(.26, .30, .52)`, golden `(1.12, .98, .80)` |
| `S.night(t, moon, moon_at, moon_size, sky, clouds, hills)` | sky, moon, clouds, hills. `moon=0` hides it. `sky=dict(top=, mid=, low=, glow=, edge=, stars=)` colors the sky |
| `S.sea(t, extra=(2.2,))` | six rows of paper waves. `extra`: more rows at these distances, put one just in front of everything that comes out of the water |
| `S.draw(name, art, at, size, roll, turn, tip, flip, alpha, shade, add, repeat, stretch, anchor)` | puts any drawing on the stage. `art` is a piece of scenery (`'hut0'`) or `(svg, box, dots)`. The `name` must be different for every thing in the picture. `solid=True` for a floor that things stand on |
| `S.strip(name, art, points, side, width, tile)` | a long bendable band, for bodies, rivers, ribbons |
| `S.glow(name, at, size, strength, color)`, `S.rays(name, at, length, strength)`, `S.motes(name, t, n, box)` | light, sunbeams, floating sparks |
| `S.talk(who, t)` | how loud this voice is now, 0 to 1. Put it into `mouth` or `jaw` |
| `S.fade(k)` | 0 is black |

**In front and behind.** Sheets are sorted by the distance from the camera to the point where they stand (`at`), not by y alone. Things that overlap need half a meter or more between them in y. For a very wide drawing put `anchor` near the middle of the picture. The wave rows stand at y = 30, 21, 13, 6, -0.75 and -4.6, and every sheet hangs about 5 m below its crest.

**Turning around.** Never let a flat character turn by making it thinner and thinner in place, that looks like cardboard. Turn at a cut, behind something, or let the whole night turn with it: `S.night(..., swing=q)` and `S.sea(..., swing=q)` with q from about -1.25 to 0 while the thing at y = 5 turns. Then it looks like a camera that circles around it (see `around` in the serpent story).

**Daylight.** `sky=` only colors the sky. For another time of day also change the sea once at the top of the story, `world.SEA[:] = [(light, dark, crest, height, waves), ... six rows]`, draw your own clouds and hills, and set `S.glowing, S.corners = .15, .2` in `frame` (the normal .55 and .46 are for night, by day they look milky). `stories/lonely_island.py` shows all of it.

**Upright.** `S.tall` is true when the picture is upright. The same lens then shows only 56 percent of the width and 1.8 times the height, so give every shot two cameras.

Helpers for motion: `ramp(t, a, b)` goes softly from 0 to 1 between second a and b, `lerp(a, b, u)` mixes, `beat(t)` is the time in 15 steps a second (use it for poses, and round poses to 0.1, because every new number is a new drawing), `wobble(t, seed)` drifts around 0.

**Players** (`kit/rig.py`, `kit/cast.py`):
- `boat(S, t, x, y, z, size, dots, **pose)`: the fisherman in his boat. Pose: `mouth, smile, happy, brow (-1 stern, 1 worried), up, gaze (x, y), blink, turn, tilt, lean, rise, light, lamp, oar, laid, back, right=((elbow), (hand), 'fist' | 'open' | 'flat' | 'grip'), left=…`. `**rowing(c, s)` is one oar stroke, `laid=` the oar at rest on the rim. `hull()` is only the front wall of the boat, to put somebody else inside.
- `snake(S, t, head, base, y, size, roll, turn, **pose)`: the serpent. Pose: `jaw (0 to 62, the open mouth is really open, you see the sky through it), lid, low, brow, soft (0 slit pupil, 1 big round pupil), gaze, ear, smile`. `turn=90` shows only an edge, `turn=180` the empty back. `hump(...)` is a piece of body in the water, `lantern_snake(...)` the serpent rolled up around a lamp, with her neck coming out behind the roll. `spiral_band(...)` is only the roll, `body_width(g)` says how wide she is g meters from the tip of her tail (use it everywhere, so she has the same proportions in every shot), `coil_neck(...)` connects a head with its roll or with the water.
- `mouthful(S, t, moon, y, size, start, base, opened, come, gulp, ...)`: she takes the moon, or anything round, between her teeth. It sits before her throat and behind her teeth, and it is always exactly as big as her mouth allows. `face(..., food=...)` is the same for a thing of your own, `in_mouth(...)` says where it fits.
- **Holding things:** `grip(x, y, turn)` gives a hand in two parts, (behind, front). Draw the first, then the stick, then the second, and the fingers close around it. `over(x, y, turn, side)` are four fingers and the thumb over the edge of a sheet, `side` 1 or -1 for the left or right hand, the arm behind the sheet ends in the hand `'palm'` (see `roll_up` in the story). Spoon, pot, lantern and oar already use them.
- `turtle(...)` and more in `kit/turtle.py`: the island turtle with her feelings, made for the second story.
- `person(look, **pose)`: villagers `BOY, WOMAN, MAN, GRAN, GIRL` or your own look `dict(cloth=, shade=, hair=, style='messy' | 'short' | 'bun' | 'tails' | 'scarf', kid=0 | 1, wide=, beard=)`. `back=True` from behind, `**bang(u)` hits a pot. Draw them with `S.draw(name, (person(BOY), PERSON_BOX, 2.), at, size)`.

**Scenery** (`kit/world.py`): `sky moon cloud0-3 hills0-1 wave0-5 glitter splash hut0-1 palm leaves jetty far beach lamps glow spark ray fog letter`. Use `art(name, ...)` to change colors, for example `art('cloud1', color='#8a5488')` or `art('letter', ch='A')`.

`dots` is how fine a drawing is printed (picture dots per unit). About 1 for things far away, 2 to 3 for normal size, 4 to 5 for close-ups.

## New characters and places
Write a new function in your story file (or a new file in `kit/`) that returns SVG text, and draw it with `S.draw(name, (my_fox(...), (x, y, w, h), 2.), at)`. The box is x, y, width, height in drawing units, y goes down, 100 units are 1 meter, and whatever lies outside the box is cut off. The point (0, 0) of the drawing stands at `at`. A fourth value makes it repeat: `(svg, box, dots, tile_width)`. Extra colors go into `<defs>` with `down(...)` and `round_(...)`. Tools in `kit/pen.py`: `curve(points, closed)` soft outline (a third value 1 makes a corner), `shape(d, fill, ink)`, `line(d, color, width)`, `cast([d, d], color)` many parts with ONE outline, `inside(d, inner)` clips, `ribbon`, `limb`, `oval`, `spiral`, `scales`, and `sheet(...)` around the finished figure for the cut edge and the shadow. Call `fresh()` at the start of the function. Finished characters (`fisher`, `person`, `serpent`) already have their `sheet`, never put them into another one, and never use `sheet` for something see-through.

What makes a character work here:
- **Draw it in one piece.** Parts of the same color go into one `cast([...])`, otherwise you see seams.
- **Every pose is a number** from 0 to 1 or -1 to 1: mouth, lids, brows, gaze, arms. Then the story can move between feelings.
- **Eyes carry the feeling.** Big, with a bright dot. Brows down at the nose are angry, up at the nose are sad. Pupils grow when someone opens up.
- **Ink line, shadow side, light side, a few details** (scales, folds, freckles). Without them it looks like clip art.
- **Hands have fingers** and really hold what they hold: part of the hand behind the thing, the fingers in front of it, and the thing moves with the hand.
- **Everything hangs together.** A head has a visible neck, also when the body is somewhere else in the picture. When something grows or is rolled up, show it in two or three steps of the same picture.
- **Whoever tells the story moves the mouth,** also when he is small in the picture.
- **Look at it alone first,** big, in several feelings, next to the fisherman and the serpent: `BLENDER --background --factory-startup --python look.py -- OUT.png "my_fox(smile=1)|(-200,-300,400,400)|2" --story stories/my_story.py`. That takes two seconds. Fix it until it is as good as they are.

## Rules that make it look good
- **The camera never stands still.** A slow push of 5 to 15 percent, sometimes a big move. Without it, it is a slide show.
- **Depth.** At least four layers in every picture, something close, something far. They slide past each other when the camera moves sideways.
- **One light tells the story.** Dark scene, one warm lamp. When the feeling changes, the light changes.
- **Two or three things live** in every shot: waves, sparks, whiskers, a blink, a swinging lamp.
- **Show what is said,** at the moment it is said. A bite lands exactly on the word.
- **Faces stay free.** Nothing in front of them, nothing cut off at the edge.
- **Big against small.** A tiny boat makes a huge monster.
- **Nothing floats.** Boats sink a little into a wave, feet stand on something, things in water have foam or a wave in front.
- **Letters are rare.** One title, maybe one word. The voice tells the rest.
- **Music** sits far below the voices and stops for the most important line. Use only music and sounds the user may use.
- **Upright video:** keep the faces in the middle, put tall things on top of each other instead of side by side, camera a bit further back, nothing important in the lowest fifth.

## Fair play
Legends belong to people. Name where a legend comes from, keep names and places right, do not mix cultures by accident, and say which part is new. Do not copy the characters, titles or voices of other channels.

MIT license, by rogygt. In *The Hungry Serpent* the moon eater is a real legend from the Philippines (Bakunawa), the ending is new. In *The Lonely Island* the old part is the sea animal that sailors take for an island, the loneliness and the girl are new.
