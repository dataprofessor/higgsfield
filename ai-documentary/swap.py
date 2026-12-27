"""Build one 4.1-second practice cut. No account or Python packages needed."""
from pathlib import Path
import os, sys, subprocess, shutil

os.chdir(Path(__file__).resolve().parent)
if not shutil.which('ffmpeg'):
    raise SystemExit('Install FFmpeg and make sure ffmpeg -version works.')
name = sys.argv[1] if len(sys.argv)>1 else 'precision'
if name not in ('precision','natural','mine'):
    raise SystemExit('Choose precision, natural, or mine.')
# Map 36 frames onto 40. Keep the entire audio track from typing.mp4.
graph = """
[0:v]fps=30,trim=end_frame=36,scale=1280:720:force_original_aspect_ratio=increase,
crop=1280:720,setsar=1,setpts='(N+gte(N,2)+gte(N,5)+gte(N,11)+gte(N,33))/(30*TB)',
fps=30:round=near,tpad=stop_mode=clone:stop=1,trim=end_frame=40[head];
[1:v]fps=30,trim=start_frame=40:end_frame=123,setpts=PTS-STARTPTS,
scale=1280:720,setsar=1[paper];
[head][paper]concat=n=2:v=1:a=0[out]"""
subprocess.run(['ffmpeg','-v','error','-y','-i',name+'.mp4','-i','typing.mp4',
    '-filter_complex',graph,'-map','[out]','-map','1:a','-t','4.1',
    '-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','copy',
    '-movflags','+faststart','cut-'+name+'.mp4'],check=True)
print('Open cut-'+name+'.mp4')
