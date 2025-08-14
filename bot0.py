from telegram.ext import ApplicationBuilder, MessageHandler, filters, CallbackQueryHandler, CommandHandler

from gpt import *
from util import *

from config import *


# тут будемо писати наш код :)
async def start(update, context):
    dialog.mode = "main"
    await send_photo(update, context, "main")
    msg = load_message("main")
    await send_text(update, context, msg)
    await show_main_menu(update, context, {
        "start": "Головне меню",
        "profile": "Генерація Tinder-профіля \uD83D\uDE0E",
        "opener": "Повідомлення для знайомства \uD83E\uDD70",
        "message": "Переписка від вашого імені \ud83D\uDE08",
        "date": "Спілкування з зірками \ud83D\uDD25",
        "gpt": "Задати питання ChatGPT \uD83E\uDDE0",
    })

# async def hello(update, context):
#     await send_text_buttons(update, context, "Hello " + update.message.text, {
#                 "btn_start": " Старт ",  # Текст і команда кнопки "Старт"
#                 "btn_stop": " Стоп "  # Текст і команда кнопки "Стоп"
#             })
#
#
# async def button_handler(update, context):
#     query = update.callback_query.data  # код кнопки
#     if query == "btn_start":
#         await send_text(update, context, "Started!!!")
#     elif query == "btn_stop":
#         await send_text(update, context, "Stopped!!!")

async def hello(update, context):
    if dialog.mode == "gpt":
        await gpt_dialog(update, context)


async def gpt(update, context):
    dialog.mode = "gpt"
    await send_photo(update, context, "gpt")
    msg = load_message("gpt")
    await send_text(update, context, msg)


async def gpt_dialog(update, context):
    text = update.message.text
    prompt = load_prompt("gpt")
    answer = await chatgpt.send_question(prompt,  text)
    await send_text(update, context, answer)


dialog = Dialog()
dialog.mode = None

chatgpt = ChatGptService(token=OPEN_AI_TOKEN)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hello))
# app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("gpt", gpt))
app.run_polling()
