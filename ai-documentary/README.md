# AI documentary video

Recreate the opening of “Can machines think?” using the supplied clips, or generate your own typewriter shot with Higgsfield.

Watch the finished documentary **[Can Machines Think? A Brief History of AI](https://www.youtube.com/watch?v=LRwBEBvvbQk)** or follow the tutorial **[How I created an AI documentary video](https://www.youtube.com/watch?v=aywwOY2-7kI)**.

Jump to [planning the story at 1:13](https://www.youtube.com/watch?v=aywwOY2-7kI&t=73s), [generating the shot at 5:04](https://www.youtube.com/watch?v=aywwOY2-7kI&t=304s) or [editing with the practice files at 7:06](https://www.youtube.com/watch?v=aywwOY2-7kI&t=426s).

## Plan the documentary

Open the [planning worksheet](planning-worksheet.md) to choose an angle, check sources, outline the film and turn the first scene into three shots.

## Try the edit first

You can use the practice clips without a Higgsfield account or credits.

1. At the [repository root](https://github.com/dataprofessor/higgsfield), click the green **Code** button and choose **Download ZIP**. Extract `higgsfield-main.zip`.
2. Install [Python 3](https://www.python.org/downloads/) and [FFmpeg](https://ffmpeg.org/download.html) with `libx264` if needed.
3. In VS Code, choose **File → Open Folder** and open `higgsfield-main/ai-documentary/practice`. Choose **Terminal → New Terminal** and run each command below.

Prefer individual files? Save [swap.py](practice/swap.py), [natural.mp4](practice/natural.mp4), [precision.mp4](practice/precision.mp4) and [typing.mp4](practice/typing.mp4) together in one [practice folder](practice/).

```sh
python3 swap.py natural
python3 swap.py precision
```

Play `cut-natural.mp4` and `cut-precision.mp4`. Watch the hands and listen to the key clicks. The keyboard shot changes while the paper and sound stay the same. Running the commands again replaces both outputs.

## Create your own shot

Open ChatGPT on desktop, type `@higgsfield` and select Higgsfield. Connect your account if prompted. Follow the [Scene 1 prompt sheet](prompt-sheet.md) one step at a time. Check the credit quote before generating.

[Compare the before and after clips](comparison/README.md) to see why we chose a different paper shot to fix the missing word.
