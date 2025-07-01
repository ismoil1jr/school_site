from django.core.management.base import BaseCommand
import telegram
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from django.conf import settings

class Command(BaseCommand):
    help = 'Telegram bot for school notifications'

    def handle(self, *args, **options):
        updater = Updater(token=settings.TELEGRAM_BOT_TOKEN, use_context=True)
        dispatcher = updater.dispatcher

        def start(update, context):
            context.bot.send_message(
                chat_id=update.effective_chat.id,
                text=f"Assalomu alaykum! Bu {settings.MAKTAB_NOMI} maktabining rasmiy boti."
            )

        start_handler = CommandHandler('start', start)
        dispatcher.add_handler(start_handler)

        updater.start_polling()
        updater.idle()