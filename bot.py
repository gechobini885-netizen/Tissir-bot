import os
import threading
from flask import Flask
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

app = Flask(__name__)

@app.route("/")
def home():
    return "TISSIR HUB Bot is running!"

def build_main_menu():
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🚗 TISSIR TRANSPORT & AGENCY", callback_data="menu_transport"))
    markup.add(InlineKeyboardButton("💼 TISSIR JOB (ቅጥር እና ዝውውር)", callback_data="menu_job"))
    markup.add(InlineKeyboardButton("🏥 TISSIR HEALTH & CPD", callback_data="menu_health"))
    markup.add(InlineKeyboardButton("🛒 TISSIR MARKET", callback_data="menu_market"))
    markup.add(InlineKeyboardButton("📢 ADVERTISE WITH US", callback_data="menu_ads"))
    return markup

@bot.message_handler(commands=["start", "menu"])
def send_welcome(message):
    welcome_text = (
        "እንኳን ወደ TISSIR HUB በደህና መጡ!\n\n"
        "የሚፈልጉትን አገልግሎት ከታች ካሉት አማራጮች ይምረጡ፦"
    )
    bot.reply_to(message, welcome_text, reply_markup=build_main_menu())

@bot.callback_query_handler(func=lambda call: True)
def handle_menu_callback(call):
    bot.answer_callback_query(call.id)
    data = call.data

    if data == "menu_transport":
        text = (
            "🚗 TISSIR TRANSPORT & AGENCY\n\n"
            "የትራንስፖርት እና የኤጀንሲ አገልግሎት መረጃዎች እዚህ ይቀርባሉ።\n"
            "ዝርዝር ፍላጎትዎን ወይም ጥያቄዎን በመልዕክት ይላኩልን።"
        )
    elif data == "menu_job":
        text = (
            "💼 TISSIR JOB (ቅጥር እና ዝውውር)\n\n"
            "የቅጥር ማስታወቂያዎች እና የዝውውር ጥያቄ/መረጃ ክፍል።\n"
            "የሚፈልጉትን ሙያ ወይም ዝውውር ዝርዝር ይላኩ።"
        )
    elif data == "menu_health":
        text = (
            "🏥 TISSIR HEALTH & CPD\n\n"
            "የጤና ባለሙያዎች መረጃ፣ CPD ስልጠናዎች እና ተዛማጅ አገልግሎቶች።\n"
            "ለበለጠ መረጃ ጥያቄዎን ይላኩልን።"
        )
    elif data == "menu_market":
        text = (
            "🛒 TISSIR MARKET\n\n"
            "ዕቃዎችን እና አገልግሎቶችን የመግዛትና የመሸጥ መረጃ ማዕከል።\n"
            "የሚሸጡትን ወይም የሚፈልጉትን ነገር ዝርዝር ይላኩ።"
        )
    elif data == "menu_ads":
        text = (
            "📢 ADVERTISE WITH US\n\n"
            "ምርትዎን፣ አገልግሎትዎን ወይም ማስታወቂያዎን በ TISSIR HUB ለማስተዋወቅ ያነጋግሩን።"
        )
    else:
        text = "እባክዎ ከሜኑ ውስጥ አንድ አማራጭ ይምረጡ።"

    bot.send_message(call.message.chat.id, text, reply_markup=build_main_menu())

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(
        message,
        f"መልዕክትዎ ደርሶናል፦ {message.text}\n\nሜኑ ለማየት /start ይበሉ።",
        reply_markup=build_main_menu()
    )

def run_bot():
    bot.infinity_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
    
