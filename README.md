# YouTube Downloader Telegram Bot

A clean and efficient Telegram bot built with Python that lets users download YouTube videos or extract audio directly from Telegram commands.

## Project Overview
This project provides a Telegram bot interface for downloading YouTube content. Users can send a YouTube link to the bot and receive either the full video or an audio-only file back in the chat. It is designed to be simple to deploy and easy to extend.

## Features
- Download YouTube videos directly from Telegram
- Extract and send audio-only files
- Simple command-based interaction
- Organized downloads folder for saved files

## Technologies Used
- Python 3
- python-telegram-bot
- yt-dlp
- Telegram Bot API

## Installation
1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a bot on Telegram via BotFather and copy the token.
5. Set your token as an environment variable:

```bash
set TELEGRAM_BOT_TOKEN=YOUR_TOKEN_HERE
```

## Running the Project
Run the bot from the project root:

```bash
python bot.py
```

## Telegram Commands
- `/start` - Show welcome message and usage
- `/video YouTube_Link` - Download and send the video
- `/audio YouTube_Link` - Download and send the audio

## Example Usage
```text
/video https://www.youtube.com/watch?v=VIDEO_ID
/audio https://www.youtube.com/watch?v=VIDEO_ID
```

## Project Structure
```
.
├── bot.py
├── downloads/
└── Screenshot_Homework4.png
```

## Learning Outcomes
- Build a Telegram bot with Python and webhooks/polling
- Integrate YouTube download workflows using `yt-dlp`
- Handle user commands, input validation, and file delivery
- Organize and manage downloaded media files

## Author Information
- Name: Your Name
- GitHub: https://github.com/your-username

## Screenshot
![Telegram Bot Screenshot](Screenshot_Homework4.png)
