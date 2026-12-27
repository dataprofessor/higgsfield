# AI documentary video

Recreate the opening of “Can machines think?” using the supplied clips, or generate your own typewriter shot with Higgsfield.

## Plan the documentary

Open the [planning worksheet](planning-worksheet.md) to choose an angle, check sources, outline the film and turn the first scene into three shots.

## Try the edit first

You can use the practice clips without a Higgsfield account or credits.

1. [Download the practice ZIP](https://raw.githubusercontent.com/dataprofessor/higgsfield/main/ai-documentary/Scene-01-practice.zip) and unzip it.
2. Install [Python 3](https://www.python.org/downloads/) and [FFmpeg](https://ffmpeg.org/download.html) with `libx264` if needed.
3. Open a terminal in the extracted `Scene-01-practice` folder, where you’ll find [swap.py](swap.py) and three MP4 files. Run each command on its own line.

```sh
python3 swap.py natural
python3 swap.py precision
```

Play `cut-natural.mp4` and `cut-precision.mp4`. Watch the hands and listen to the key clicks. The keyboard shot changes while the paper and sound stay the same. Running the commands again replaces both outputs.

## Create your own shot

Open ChatGPT on desktop, type `@higgsfield` and select Higgsfield. Connect your account if prompted. Follow the [Scene 1 prompt sheet](prompt-sheet.md) one step at a time. Check the credit quote before generating.

[Compare the before and after clips](comparison/README.md) to see why we chose a different paper shot to fix the missing word.
