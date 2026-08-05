from telegram import Update


async def welcome(update: Update, context):

    if update.message is None:
        return

    if not update.message.new_chat_members:
        return

    for member in update.message.new_chat_members:

        name = member.first_name

        text = (
            f"🌸 Hii {name}! 😊\n\n"
            f"Welcome to our community ❤️\n"
            f"Hope you'll have an amazing time here!\n\n"
            f"Feel free to chat and enjoy yourself ✨"
        )

        await update.message.reply_text(text)