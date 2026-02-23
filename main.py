from pathlib import Path
import subprocess
import random

videos_folder = Path("./videos")

videos_paths = []
for video in videos_folder.glob("*.mp4"):
    videos_paths.append(video)

command_to_run = ["mpv"]

random.shuffle(videos_paths) 

for video_path in videos_paths:
    command_to_run.append(video_path)


subprocess.run(command_to_run)