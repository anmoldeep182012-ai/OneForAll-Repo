from pyrogram import *
from pyrogram import filters
from pyrogram.types import *
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message

from Oneforall import app


# vc on
@app.on_message(filters.video_chat_started)
async def brah(_, msg):
    await msg.reply("**😍ᴠɪᴅᴇᴏ ᴄʜᴀᴛ sᴛᴀʀᴛᴇᴅ🥳**")


# vc off
@app.on_message(filters.video_chat_ended)
async def brah2(_, msg):
    await msg.reply("**😕ᴠɪᴅᴇᴏ ᴄʜᴀᴛ ᴇɴᴅᴇᴅ💔**")


# invite members on vc
@app.on_message(filters.video_chat_members_invited)
async def brah3(app: app, message: Message):
    text = f"➻ {message.from_user.mention}\n\n**๏ ɪɴᴠɪᴛɪɴɢ ɪɴ ᴠᴄ ᴛᴏ :**\n\n**➻ **"
    x = 0
    for user in message.video_chat_members_invited.users:
        try:
            text += f"[{user.first_name}](tg://user?id={user.id}) "
            x += 1
        except Exception:
            pass

    try:
        invite_link = await app.export_chat_invite_link(message.chat.id)
        add_link = f"https://t.me/{app.username}?startgroup=true"
        reply_text = f"{text} 🤭🤭"

        await message.reply(
            reply_text,
            reply_markup=InlineKeyboardMarkup(
                [
                    [InlineKeyboardButton(text="๏ ᴊᴏɪɴ ᴠᴄ ๏", url=add_link)],
                ]
            ),
        )
    except Exception as e:
        print(f"Error: {e}")


import aiohttp
from pyrogram import filters

from config import GOOGLE_SEARCH_API_KEY, GOOGLE_SEARCH_ENGINE_ID
from Oneforall import app
from Oneforall.utils.safe_math import safe_calculate


@app.on_message(filters.command("math", prefixes=["/"]))
async def calculate_math(client, message):
    expression = message.text.split(None, 1)[1] if len(message.command) > 1 else ""
    try:
        result = safe_calculate(expression)
        response = f"Result: {result}"
    except (ValueError, SyntaxError, ArithmeticError, OverflowError):
        response = "Invalid expression"
    await message.reply_text(response)


@app.on_message(filters.command("spg", prefixes=["/", "!", "."]))
async def search(client, message):
    if len(message.command) < 2:
        return await message.reply_text("Usage: /spg search terms")
    if not GOOGLE_SEARCH_API_KEY or not GOOGLE_SEARCH_ENGINE_ID:
        return await message.reply_text("Google search is not configured on this bot.")

    status = await message.reply_text("Searching...")
    params = {
        "key": GOOGLE_SEARCH_API_KEY,
        "cx": GOOGLE_SEARCH_ENGINE_ID,
        "q": " ".join(message.command[1:]),
        "start": 1,
    }
    try:
        timeout = aiohttp.ClientTimeout(total=12)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(
                "https://www.googleapis.com/customsearch/v1", params=params
            ) as response:
                response.raise_for_status()
                payload = await response.json()
        items = payload.get("items", [])
        if not items:
            return await status.edit_text("No results found.")
        lines = []
        for item in items[:8]:
            title = item.get("title", "Untitled")
            link = item.get("link", "")
            if link.startswith(("https://", "http://")):
                lines.append(f"• [{title}]({link})")
        await status.edit_text("\n".join(lines) or "No usable results found.", disable_web_page_preview=True)
    except (aiohttp.ClientError, ValueError):
        await status.edit_text("Search request failed. Check the Google Search API configuration.")
