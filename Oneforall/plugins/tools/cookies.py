from pathlib import Path

from pyrogram import filters

from config import OWNER_ID
from Oneforall import app as bot

COOKIE_DIR = Path("cookies")
COOKIE_DIR.mkdir(parents=True, exist_ok=True)
MAX_COOKIE_FILE_SIZE = 1024 * 1024


def clean_cookies(latest_file: Path) -> None:
    for candidate in COOKIE_DIR.glob("*.txt"):
        if candidate != latest_file:
            candidate.unlink(missing_ok=True)


@bot.on_message(filters.command("coupdate") & filters.private & filters.user(OWNER_ID))
async def upload_cookie(client, message):
    document = message.reply_to_message.document if message.reply_to_message else None
    if not document or not (document.file_name or "").lower().endswith(".txt"):
        return await message.reply("Reply to a .txt cookie file with /coupdate.")
    if not document.file_size or document.file_size > MAX_COOKIE_FILE_SIZE:
        return await message.reply("Cookie file must be between 1 byte and 1 MB.")

    file_path = COOKIE_DIR / "cookie.txt"
    await message.reply_to_message.download(file_name=str(file_path))
    clean_cookies(file_path)
    try:
        file_path.chmod(0o600)
    except OSError:
        pass
    await message.reply("Cookie file updated securely.")
