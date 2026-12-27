# Scene 1 • Why the paper shot matters

Watch [before.mp4](before.mp4) at 3.5 seconds. In the earlier take, “think” is already there while the space for “machines” is blank. At about 4.29 seconds, the whole word appears at once. This silent excerpt keeps that late appearance so you can spot the error.

In [after.mp4](after.mp4), watch the letters build up in order. By 2.8 seconds you can read “machines” before “think” finishes. The question is complete at the end.

**What fixed it?** We chose a different paper take. The correct letters are already present in [typing.mp4](../practice/typing.mp4). The Python script swaps only the keyboard shot. It cannot restore missing letters in the paper footage.

## Try it yourself

1. Follow the [download instructions](../README.md#try-the-edit-first). The [practice folder](../practice/) contains the script and all three input clips.
2. With Python 3 and FFmpeg installed, open Terminal in that folder.
3. Run the two commands below. They replace any earlier outputs with the same names.

```sh
python3 swap.py natural
python3 swap.py precision
```

Compare `cut-natural.mp4` and `cut-precision.mp4`. The [finished example](after.mp4) uses the precision take. The first 40 frames differ. Both use the same paper shot from frame 40 onward and the same typing audio for the full 4.1 seconds. The earlier failed excerpt is for comparison only.
