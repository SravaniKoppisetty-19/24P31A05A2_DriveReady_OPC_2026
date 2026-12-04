import asyncio
import logging
import os
import uuid

from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)

from langgraph.types import Command
from langgraph.errors import GraphRecursionError

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[
        logging.FileHandler("team.log"),
        logging.StreamHandler()
    ]
)

logging.getLogger("httpx").setLevel(logging.WARNING)

from team import graph

log = logging.getLogger("team")

OWNER_CHAT_ID = int(os.environ["OWNER_CHAT_ID"])

pending = {}


def run_team(payload, tid):
    config = {
        "configurable": {"thread_id": tid},
        "recursion_limit": 15
    }

    return graph.invoke(payload, config)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hi! I'm the Sweet Crumbs helper. Ask about cakes, or place an order."
    )


async def myid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Your chat id is {update.effective_chat.id}"
    )


async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    chat_id = update.effective_chat.id
    message = update.message.text.strip()

    if message.lower().startswith("owner:"):
        message = message[6:].strip()

    if chat_id == OWNER_CHAT_ID:
        message = "Owner: " + message

    tid = str(uuid.uuid4())

    log.info(
        "telegram: new request from %s",
        "owner" if chat_id == OWNER_CHAT_ID else "customer"
    )

    try:
        result = await asyncio.to_thread(
            run_team,
            {"message": message, "done": []},
            tid
        )

    except GraphRecursionError:
        await update.message.reply_text(
            "Sorry, that took longer than expected. The owner will reply personally."
        )
        return

    except Exception:
        log.exception("team error")

        await update.message.reply_text(
            "Sorry, something went wrong. Please try again in a minute."
        )
        return

    if "__interrupt__" in result:

        order = result["__interrupt__"][0].value["order"]

        pending[tid] = chat_id

        buttons = InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    "Approve",
                    callback_data=f"yes|{tid}"
                ),
                InlineKeyboardButton(
                    "Decline",
                    callback_data=f"no|{tid}"
                )
            ]
        ])

        await context.bot.send_message(
            OWNER_CHAT_ID,
            f"New order: {order['name']} · "
            f"{order['qty']} x {order['item']} · "
            f"{order['date']} · Rs {order['total']}",
            reply_markup=buttons
        )

    await update.message.reply_text(
        result.get("reply", "Thanks! We'll get back to you.")
    )


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    if query.from_user.id != OWNER_CHAT_ID:
        return

    answer, tid = query.data.split("|")

    customer = pending.pop(tid, None)

    if customer is None:
        await query.edit_message_text("Already handled.")
        return

    result = await asyncio.to_thread(
        run_team,
        Command(resume=answer),
        tid
    )

    status = "Approved" if answer == "yes" else "Declined"

    await query.edit_message_text(
        query.message.text + "\n" + status
    )

    await context.bot.send_message(
        customer,
        result["reply"]
    )


def main():

    app = (
        Application.builder()
        .token(os.environ["TELEGRAM_BOT_TOKEN"])
        .build()
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("myid", myid))

    app.add_handler(
        CallbackQueryHandler(on_button)
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            on_message
        )
    )

    app.run_polling(
        allowed_updates=Update.ALL_TYPES
    )


if __name__ == "__main__":
    main()
