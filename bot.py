import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.environ.get("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я твой рабочий бот.\n\n"
        "Просто напиши задачу — я её сохраню и подтвержу.\n\n"
        "Команды:\n"
        "/task — добавить задачу\n"
        "/list — показать все задачи\n"
        "/done — отметить выполненной"
    )

tasks = []

async def add_task(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        task = " ".join(context.args)
        tasks.append({"task": task, "done": False})
        await update.message.reply_text(f"✅ Задача добавлена:\n{task}")
    else:
        await update.message.reply_text("Напиши задачу после команды. Пример:\n/task Позвонить Ахмету")

async def list_tasks(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not tasks:
        await update.message.reply_text("Задач пока нет. Добавь через /task")
        return
    text = "📋 Твои задачи:\n\n"
    for i, t in enumerate(tasks, 1):
        status = "✅" if t["done"] else "⬜"
        text += f"{status} {i}. {t['task']}\n"
    await update.message.reply_text(text)

async def done_task(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        try:
            num = int(context.args[0]) - 1
            tasks[num]["done"] = True
            await update.message.reply_text(f"✅ Выполнено: {tasks[num]['task']}")
        except:
            await update.message.reply_text("Укажи номер задачи. Пример:\n/done 1")
    else:
        await update.message.reply_text("Укажи номер задачи. Пример:\n/done 1")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    tasks.append({"task": text, "done": False})
    await update.message.reply_text(f"📝 Записал:\n{text}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("task", add_task))
    app.add_handler(CommandHandler("list", list_tasks))
    app.add_handler(CommandHandler("done", done_task))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
