# Sian Bot

A modular, multi-feature Python chat bot built with AI conversation capabilities, automated group moderation, interactive menus, media utilities, and built-in multiplayer games.

## Features

### AI & Core Utilities
- **AI Chat & Personality:** Conversational AI integration (`ai.py`, `personality.py`) with customizable branding and UI menus (`branding.py`, `menu_ui.py`, `menus.py`).
- **Access Control & Rate Limiting:** Permission management (`access.py`, `access_list.json`) and anti-abuse throttling (`rate_limit.py`).
- **Creative & Utility Commands:** `/start`, `/chat`, `/poem`, `/story`, `/aesthetic`, `/whoami`, `/developer`, `/backup`, and `/reset`.
- **Media Handling:** Photo utilities (`photos.py`).

### Group Management & Moderation
- **Security Guards:** Automated flood control (`flood_guard.py`), link filtering (`link_guard.py`), bad-word filtering (`word_guard.py`), and group lockdown (`lockdown.py`).
- **Admin Tools:** Admin sync (`admin_sync.py`), enforcement (`enforcement.py`), moderation (`moderation.py`), purge (`purge.py`), promote commands (`promote_commands.py`), join requests (`join_requests.py`), verification (`verification.py`), and reporting (`report.py`).
- **Community & Tracking:** Member tracking (`member_tracker.py`), user info (`userinfo.py`), leaderboards (`leaderboard.py`), stats (`stats.py`), invites (`invites.py`), and `/tagall`.

### Entertainment & Info
- **Football & Music:** Dedicated football updates/menus (`football.py`, `football_menu.py`) and music commands/menus (`music.py`, `music_menu.py`).
- **News & Social:** News feed (`news.py`), anonymous confessions (`confess.py`), and roast commands (`roast.py`).
- **Built-in Group Games (`commands/group/games/`):**
  - Hangman (`hangman.py`)
  - Rock, Paper, Scissors (`rps.py`)
  - Tic-Tac-Toe (`tictactoe.py`)
  - Trivia (`trivia.py`)
  - Word Chain (`word_chain.py`)

## Project Structure
- `main.py` / `bot.py` — Entry points and bot initialization
- `ai.py` / `personality.py` — AI chat and persona logic
- `access.py` — Role-based access control
- `rate_limit.py` — Request rate limiting
- `menu_ui.py` / `menus.py` — Interactive menu interfaces
- `requirements.txt` — Python dependencies
- `commands/` — Core & creative commands
- `commands/group/` — Moderation, utility & entertainment modules
- `commands/group/games/` — Interactive group games

## Setup & Installation
1. Clone the repository:
   git clone https://github.com/LowkeyIsHim/sian-bot.git
   cd sian-bot
2. Install dependencies:
   pip install -r requirements.txt
3. Configure your environment variables (bot token, API keys) in a local `.env` file (never commit real secrets).
4. Start the bot:
   python main.py
