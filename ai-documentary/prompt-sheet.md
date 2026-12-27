# Prompt Sheet

**Scene 1**

A typist begins to type **“Can machines think?”** The camera stays on the keys for the first three letters. In the edit, we cut to the question on paper and then to [Alan Turing’s 1950 article](https://doi.org/10.1093/mind/LIX.236.433).

This exercise creates the keyboard shot. The paper, journal scan and final sound mix are separate parts of the documentary edit.

Open ChatGPT on desktop, type `@higgsfield` and select Higgsfield. Connect your account if prompted. Use the copy button on each block and send one prompt at a time in the same chat.

**Steps 3, 4 and 6 can spend credits.** The limits below are examples from the tutorial. Check your current quote and adjust the limits before sending. Replace anything in square brackets.

## 1. Plan the shot

```text
I’m making the opening of a documentary about AI. Turn the question
“Can machines think?” into two prompts, one for a still photograph
and one for a four-second animation of that photograph.

Show a black enamel typewriter from the 1950s with round glass keys,
a standard QWERTY layout and warm window light. Frame both hands
from slightly above. In the first 1.2 seconds, the typist holds Shift
for C, releases Shift, then taps A and N separately. Each key springs
back up. Stay on the keyboard. I’ll cut to the paper in the edit.

Plan for Nano Banana and Seedance 2.0 Mini. Show the prompts,
settings and details to check between shots. Do not generate yet.
```

## 2. Compare credit quotes

```text
Quotes only. Estimate one 16:9 Nano Banana reference still.
Compare compatible image-to-video models for animating that still.
Include Seedance 2.0 Mini and Seedance 2.6 Flash if available.

Request one four-second 16:9 clip at 480p with native audio.
List any different minimum durations or resolutions separately.
Show the still cost, clip cost and combined total for each option.
Flag unavailable estimates. Do not generate or spend credits.
```

Check the resolution and duration before comparing totals. The recorded Mini quote was two credits for the clip. The still was quoted at one credit, but our account offered a zero-credit allowance. Your options may differ.

## 3. Generate the still

```text
Generate one 16:9 Nano Banana still only. Maximum 1 credit, stop if
higher. No retries. Documentary photograph from just above a black
1950s mechanical typewriter. Round chrome-rimmed black glass keys
with ivory QWERTY lettering. Two adult hands poised to type Can,
with C, A and N visible. Warm window light on a maple desk.
No captions. Show the image and cost. State the quote before
calling generation.
```

Open the image at full size. Read the letter rows from left to right. A should be above and to the left of C. The bottom row should include **C V B N** in that order. Our test image had an extra row. For a finished shot, correct that before animating.

## 4. Animate the selected frame

Select the still you want to use. If the chat contains multiple images, attach the right one as the first frame.

```text
Check that the typewriter still is ready. Use that exact image as
the first frame for one Higgsfield Seedance 2.0 Mini video,
4 seconds, 16:9, 480p, native audio. Show the quote first.
Generate once only if at most 2 credits, no retries.

An experienced typist holds Shift for C, releases Shift, taps A
then N in 1.2 seconds. Each key springs back with a crisp tap.
Continue typing fluently. Keep lighting, labels and framing fixed.
Show result and cost.
```

Play the clip once with sound, then pause on each key press. Can you distinguish all three taps? Do the letters stay fixed? Download the original before revising.

## 5. Revise one detail

If the shot works, stop here. Otherwise describe one visible problem. For example, if two keys move together, ask for the first key to return fully before the next press.

```text
Keep the selected reference, lighting, framing and motion model.
At [timestamp], I see [specific issue]. Change only [one detail].
Show the revised prompt and a fresh quote for replacing just the
keyboard shot. Wait for my approval. Do not generate yet.
```

## 6. Approve the revision

```text
Generate one revised keyboard shot using [model], [duration],
[aspect ratio], [resolution] and [audio setting]. Use the revised
prompt we just reviewed. Maximum total for this revision is
[credit limit] credits. Stop if the quote changes. No retries.
Keep the original take available for comparison.
```

Compare the takes at the same timestamp. Keep the clearest key presses, then cut to the paper as the typist finishes “Can”. If the sound from another take fits better, keep it on a separate audio track.

## 7. Swap the opening shot with Python

[Download the practice folder](https://raw.githubusercontent.com/dataprofessor/higgsfield/main/ai-documentary/Scene-01-practice.zip) and unzip it. It contains the script and all three input videos.

[Watch the earlier take](comparison/before.mp4) and [the finished practice cut](comparison/after.mp4). At 3.5 seconds, look between “Can” and “think” in the first video. The missing word pops in late. Choosing a different paper take solves that problem. The script below changes only the opening keyboard shot. [See the comparison and checks](comparison/README.md).

Like the sound of one take and the hands from another? [Open the tested swap.py](swap.py) and use **Download raw file** to save it, or use the copy in the Scene 1 practice folder. Python chooses the take. FFmpeg joins the pictures and keeps the typing audio.

### Recreate the edit in Codex

Make a fresh folder with copies of `natural.mp4`, `precision.mp4` and `typing.mp4` from the practice pack. Open that folder in Codex, start a new chat and paste this prompt. Review the proposed changes and commands before granting permission.

```text
Create swap.py in this folder using Python and FFmpeg.
Choose natural.mp4, precision.mp4 or mine.mp4 by name.
Fit the first 36 keyboard frames into 40 frames at 30 fps.
Then use frames 40 through 122 of typing.mp4.
Keep the full audio from typing.mp4. Save a 4.1-second
1280 × 720 video as cut-<name>.mp4. Preserve the inputs.
Test natural and precision. Check the duration and audio.
```

The prompt describes the edit. Generated code can differ from the tested file. The supplied script repeats frames at specific points to keep the taps aligned.

### Run the tested version

Use Python 3 and FFmpeg with libx264. Open a terminal in the folder containing the script and the clips. Move any existing `cut-natural.mp4` and `cut-precision.mp4` files you want to keep, since running these commands replaces those outputs.

```sh
python3 swap.py natural
python3 swap.py precision
```

Compare the first 40 frames of the two outputs. From frame 40 onward, the paper should match. Listen for the same key clicks throughout. To try your own keyboard take, add a landscape clip at least 1.2 seconds long named `mine.mp4` and run `python3 swap.py mine`.
