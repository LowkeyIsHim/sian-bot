"""
Entry point

It starts the bot using long polling, no webhook/port needed,
"""

import access
from telegram import Update
from bot import build_app


def main():
    access.init()
    app = build_app()
    print("Sian bot starting (polling)...")
    app.run_polling(drop_pending_updates=True, allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
