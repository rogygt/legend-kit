"""The reel: puts the pictures and a sound file together to an mp4, with the video editor inside Blender. No other program needed."""
import os, sys


def make(pictures, target, w, h, fps, sound=None, start=0., music=None, volume=.35):
    import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; r.fps = 30; r.fps_base = 30 / fps; s.view_settings.view_transform = 'Standard'; e = s.sequence_editor_create(); S = e.strips if hasattr(e, 'strips') else e.sequences; i = S.new_image('pictures', pictures[0], 1, 1, fit_method='FIT')
    for p in pictures[1:]: i.elements.append(os.path.basename(p))
    n = len(pictures); i.frame_final_duration = n; s.frame_start, s.frame_end = 1, n
    if sound: a = S.new_sound('sound', os.path.abspath(sound), 2, 1); a.frame_offset_start = start * fps; a.frame_start = 1 - start * fps
    if music: m = S.new_sound('music', os.path.abspath(music), 3, 1); m.volume = volume; m.frame_final_duration = min(m.frame_final_duration, n)
    if hasattr(r.image_settings, 'media_type'): r.image_settings.media_type = 'VIDEO'
    r.image_settings.file_format = 'FFMPEG'; f = r.ffmpeg; f.format = 'MPEG4'; f.codec = 'H264'; f.constant_rate_factor = 'HIGH'; f.ffmpeg_preset = 'GOOD'; f.audio_codec = 'AAC' if sound or music else 'NONE'; f.audio_bitrate = 192; r.use_file_extension = False; r.filepath = target; r.use_sequencer = True; sys.stdout.flush(); keep, null = os.dup(1), os.open(os.devnull, os.O_WRONLY); os.dup2(null, 1)      # Blender would print one line per picture
    try: bpy.ops.render.render(animation=True)
    finally: os.dup2(keep, 1); os.close(keep); os.close(null)
