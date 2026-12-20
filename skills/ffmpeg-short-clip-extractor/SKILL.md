---
name: ffmpeg-short-clip-extractor
description: Turn long videos into vertical short clips with FFmpeg — finding cut points via scene and silence detection, reframing to 9:16, normalising loudness, and optionally burning subtitles. Use when a user wants Shorts/Reels/TikTok clips from a podcast, stream, tutorial, or interview and prefers scriptable FFmpeg commands over a GUI editor.
---

# FFmpeg Short Clip Extractor

Go from one long video to a batch of clean, vertical, loudness-normalised
shorts using repeatable FFmpeg commands the user can re-run and tweak.

## Scope and Inputs

- Source file path, its duration, resolution, and frame rate (`ffprobe`).
- Target: platform (Shorts/Reels/TikTok), clip length range (e.g. 20–55s),
  how many clips, and whether subtitles should be burned in or sidecar.
- Whether the subject is centred, off-centre, or split-screen — this decides
  crop vs. blur-pad reframing.
- Confirm the user has rights to clip and republish the source material.

## Workflow

1. **Inspect.** Run `ffprobe` for streams, dimensions, fps, audio layout.
   Note variable frame rate, which should be normalised on output.
2. **Find candidate moments.**
   - Scene changes: `ffmpeg -i in.mp4 -vf "select='gt(scene,0.4)',showinfo" -f null -`
     and read the timestamps from the log.
   - Silence: `ffmpeg -i in.mp4 -af silencedetect=noise=-35dB:d=0.6 -f null -`
     to find natural speech boundaries for clean cuts.
   - Combine with any transcript or chapter markers the user provides;
     prefer moments with a clear hook in the first 2 seconds.
3. **Propose a cut list** before rendering: start, end, one-line reason,
   suggested title/hook text. Let the user approve or adjust.
4. **Reframe to 9:16 (1080×1920).**
   - Centred subject: `crop=ih*9/16:ih,scale=1080:1920`.
   - Off-centre: crop with an x offset, e.g. `crop=ih*9/16:ih:(iw-ih*9/16)*0.75:0`.
   - Wide/split content: blur-pad — split, scale background to fill with
     `boxblur`, overlay the scaled foreground centred.
5. **Cut and encode each clip.** Use accurate seeking (input `-ss` before
   `-i` for speed, re-encode for frame accuracy):
   `ffmpeg -ss START -to END -i in.mp4 -vf "<reframe>,fps=30" -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 160k clip01.mp4`
6. **Normalise loudness** to about -14 LUFS for social platforms:
   `-af loudnorm=I=-14:TP=-1.5:LRA=11`. For strict accuracy use the
   two-pass measured variant; one pass is fine for most clips.
7. **Subtitles (optional).** Burn in with `-vf subtitles=clip01.srt` after
   the reframe filter, styling via `force_style` (font size, outline,
   bottom margin safe from platform UI). Or mux a sidecar `.srt` and skip
   burn-in when the platform supports captions.
8. **Batch.** Emit a small shell script or loop over a CSV of
   start,end,title so the whole set renders in one run with consistent
   naming (`clip01-hook-slug.mp4`).

## Quality Checks / Verification

- `ffprobe` each output: 1080×1920, expected duration, audio present.
- Spot-check first and last frames: no black frames, subject not cropped
  out, subtitles inside the safe area.
- Listen for clipped words at cut points; nudge boundaries to silence.
- Confirm loudness is consistent across the batch, not per-clip random.

## Common Pitfalls

- Stream-copy cutting (`-c copy`) landing on keyframes, not chosen times.
- Cropping a wide shot so speakers at the edges disappear — use blur-pad.
- Subtitles hidden behind platform captions/buttons at the bottom.
- Rendering everything before the user approves the cut list.

## Expected Output

The approved cut list, the exact FFmpeg commands (or batch script) used,
the rendered clip files with names and durations, and notes on reframing
choices per clip so the user can re-run with different moments.

*Original skill written for this catalogue, informed by trending community practice; background: https://whatstrending.ai/repos/topics/claude-code-skills*
