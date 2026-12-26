# Sian Bot

A modular, multi-feature Python chat bot built with AI conversation capabilities, automated group moderation, interactive menus, media utilities, and built-in multiplayer games[span_0](start_span)[span_0](end_span)[span_1](start_span)[span_1](end_span)[span_2](start_span)[span_2](end_span)[span_3](start_span)[span_3](end_span)[span_4](start_span)[span_4](end_span).

## Features

### AI & Core Utilities
- **AI Chat & Personality:** Conversational AI integration (`ai.py`, `personality.py`) with customizable branding and UI menus (`branding.py`, `menu_ui.py`, `menus.py`)[span_5](start_span)[span_5](end_span).
- **Access Control & Rate Limiting:** Permission management (`access.py`, `access_list.json`) and anti-abuse throttling (`rate_limit.py`)[span_6](start_span)[span_6](end_span).
- **Creative & Utility Commands:** `/start`, `/chat`, `/poem`, `/story`, `/aesthetic`, `/whoami`, `/developer`, `/backup`, and `/reset`[span_7](start_span)[span_7](end_span).
- **Media Handling:** Photo utilities (`photos.py`)[span_8](start_span)[span_8](end_span).

### Group Management & Moderation
- **Security Guards:** Automated flood control (`flood_guard.py`), link filtering (`link_guard.py`), bad-word filtering (`word_guard.py`), and group lockdown (`lockdown.py`)[span_9](start_span)[span_9](end_span)[span_10](start_span)[span_10](end_span).
- **Admin Tools:** Admin sync (`admin_sync.py`), enforcement (`enforcement.py`), moderation (`moderation.py`), purge (`purge.py`), promote commands (`promote_commands.py`), join requests (`join_requests.py`), verification (`verification.py`), and reporting (`report.py`)[span_11](start_span)[span_11](end_span)[span_12](start_span)[span_12](end_span).
- **Community & Tracking:** Member tracking (`member_tracker.py`), user info (`userinfo.py`), leaderboards (`leaderboard.py`), stats (`stats.py`), invites (`invites.py`), and `/tagall`[span_13](start_span)[span_13](end_span)[span_14](start_span)[span_14](end_span).

### Entertainment & Info
- **Football & Music:** Dedicated football updates/menus (`football.py`, `football_menu.py`) and music commands/menus (`music.py`, `music_menu.py`)[span_15](start_span)[span_15](end_span)[span_16](start_span)[span_16](end_span).
- **News & Social:** News feed (`news.py`), anonymous confessions (`confess.py`), and roast commands (`roast.py`)[span_17](start_span)[span_17](end_span)[span_18](start_span)[span_18](end_span).
- **Built-in Group Games (`commands/group/games/`):**[span_19](start_span)[span_19](end_span)
  - Hangman (`hangman.py`)[span_20](start_span)[span_20](end_span)
  - Rock, Paper, Scissors (`rps.py`)[span_21](start_span)[span_21](end_span)
  - Tic-Tac-Toe (`tictactoe.py`)[span_22](start_span)[span_22](end_span)
  - Trivia (`trivia.py`)[span_23](start_span)[span_23](end_span)
  - Word Chain (`word_chain.py`)[span_24](start_span)[span_24](end_span)

## Project Structure
- `main.py` / `bot.py` — Entry points and bot initialization[span_25](start_span)[span_25](end_span)
- `ai.py` / `personality.py` — AI chat and persona logic[span_26](start_span)[span_26](end_span)
- `access.py` — Role-based access control[span_27](start_span)[span_27](end_span)
- `rate_limit.py` — Request rate limiting[span_28](start_span)[span_28](end_span)
- `menu_ui.py` / `menus.py` — Interactive menu interfaces[span_29](start_span)[span_29](end_span)
- `requirements.txt` — Python dependencies[span_30](start_span)[span_30](end_span)
- `commands/` — Core & creative commands[span_31](start_span)[span_31](end_span)
- `commands/group/` — Moderation, utility & entertainment modules[span_32](start_span)[span_32](end_span)[span_33](start_span)[span_33](end_span)
- `commands/group/games/` — Interactive group games[span_34](start_span)[span_34](end_span)

## Setup & Installation
1. Clone the repository:
   git clone https://github.com/LowkeyIsHim/sian-bot.git
   cd sian-bot
2. Install dependencies:
   pip install -r requirements.txt
3. Configure your environment variables (bot token, API keys) in a local `.env` file (never commit real secrets).
4. Start the bot:
   python main.py
