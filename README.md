# legend-kit

Tell a legend as an animated paper film. You write the story, Claude Code builds it: flat paper sheets in real depth, a camera that never stops, characters that talk. For long videos and for Shorts.

**Free. MIT license.** You need [Claude Code](https://claude.com/claude-code) (paid plan), [Blender](https://www.blender.org) (free) and a normal browser like Chrome or Edge.

## Start
1. Give Claude Code this link and say: *Install this skill and render the test pictures.*
2. Then tell it your story: *Tell the legend of the giant turtle that carries an island. It is lonely. Make it a 50 second Short.*
3. Claude shows you pictures first. Say what you want different. Then it renders the film.

By hand: put the folder `legend-kit` into `.claude/skills/` of your project, or into `~/.claude/skills/` for all projects.

## What is inside
- `stories/hungry_serpent.py`: the whole film from the video, 97 seconds, 23 shots. `stories/lonely_island.py`: a second film at sunrise, 23 seconds, wide and upright, made only with this kit. `stories/first_night.py`: the shortest possible story, copy this one.
- `kit/`: the pen (shapes), the cast (fisherman, serpent, villagers), the turtle, the world (sea, moon, huts, palms), the stage (Blender), the press (browser).
- `make.py` renders, `look.py` shows single drawings, `voices.py` turns your recordings (or the computer's voice) into sound and mouth movement.
- `SKILL.md`: how Claude uses all of this, and the rules that make it look good.

Voices and music are not included. Record your own voice, it is worth it.

The moon eater Bakunawa is a real legend from the Philippines. The ending of *The Hungry Serpent* is new.
