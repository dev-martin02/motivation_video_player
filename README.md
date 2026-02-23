# Motivation Video Player

A simple Python script that randomly shuffles and plays motivational videos from your collection using mpv.

## Description

This project automatically plays all MP4 videos in the `videos` folder in a randomized order. Perfect for starting your day with inspiration or getting motivated during work breaks.

## Requirements

- Python 3.13 or higher
- [mpv](https://mpv.io/) media player

### Installing mpv

**Windows:**
```bash
winget install mpv
```
or download from https://mpv.io/installation/

**Linux:**
```bash
sudo apt install mpv  # Debian/Ubuntu
sudo dnf install mpv  # Fedora
```

**macOS:**
```bash
brew install mpv
```

## Project Structure

```
motivation/
├── main.py           # Main script
├── pyproject.toml    # Project configuration
├── README.md         # This file
└── videos/           # Place your MP4 videos here
```

## Usage

1. Add your motivational MP4 videos to the `videos` folder
2. Run the script:
   ```bash
   python main.py
   ```

The script will:
- Scan the `videos` folder for all `.mp4` files
- Randomly shuffle the video order
- Play all videos sequentially using mpv

## Features

- 🎲 Random video playback order
- 🎬 Automatic batch playback of all videos
- ⚡ Simple and lightweight 
- 🔧 Easy to customize

## Tips

- Press `q` to quit mpv during playback
- Press `space` to pause/resume
- Press `f` for fullscreen mode
- Use arrow keys to seek forward/backward

## License

This is a personal project. Feel free to use and modify as needed.