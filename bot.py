import os
import threading
from flask import Flask
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

# የ TISSIR HUB የድረ-ገጽ ሊንክህን እዚህ ያስገቡ (ለምሳሌ የ Netlify URL)
BASE_URL = os.environ.get("TISSIR_WEB_URL", "https://tissir-hub.netlify.app")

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

def build_service_markup(url, label="🌐 ድረ-ገጹን ይክፈቱ"):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(label, url=url))
    markup.add(InlineKeyboardButton("🔙 ወደ ዋናው ሜኑ ተመለስ", callback_data="back_to_main"))
    return markup

@bot.message_handler(commands=["start", "menu"])
def send_welcome(message):
    welcome_text = (
        "እንኳን ወደ *TISSIR HUB* በደህና መጡ!\n\n"
        "የሚፈልጉትን አገልግሎት ከታች ካሉት አማራጮች ይምረጡ፦"
    )
    bot.send_message(
        message.chat.id,
        welcome_text,
        parse_mode="Markdown",
        reply_markup=build_main_menu()
    )

@bot.callback_query_handler(func=lambda call: True)
def handle_menu_callback(call):
    bot.answer_callback_query(call.id)
    data = call.data
    user_name = call.from_user.first_name or "ተጠቃሚ"
    chat_id = call.message.chat.id

    if data == "back_to_main":
        bot.send_message(
            chat_id,
            "ዋናው የ *TISSIR HUB* ሜኑ፦",
            parse_mode="Markdown",
            reply_markup=build_main_menu()
        )
        return

    if data == "menu_transport":
        text = (
            f"🚗 *TISSIR TRANSPORT & AGENCY* ({user_name})\n\n"
            "• የትራንስፖርት አገልግሎት እና የኤጀንሲ መረጃ ማዕከል።\n"
            "• ፍላጎትዎን ሲልኩ፦ መነሻና መድረሻ ቦታ፣ የተሽከርካሪ/አገልግሎት ዓይነት እና ስልክ ቁጥር ያካትቱ።"
        )
        url = f"{BASE_URL}/#transport"
        btn_text = "🌐 Transport & Agency ገጽ ይክፈቱ"

    elif data == "menu_job":
        text = (
            f"💼 *TISSIR JOB (ቅጥር እና ዝውውር)* ({user_name})\n\n"
            "• ክፍት የስራ ማስታወቂያዎች፣ የቅጥር ጥሪዎች እና የዝውውር ፍላጎት ማስተናገጃ።\n"
            "• መረጃ ሲልኩ፦ የሙያ ዘርፍ፣ የትምህርት/ልምድ ደረጃ፣ ቦታ (ቅጥር ወይም ዝውውር) ይግለጹ።"
        )
        url = f"{BASE_URL}/#job"
        btn_text = "🌐 Job & Transfer ገጽ ይክፈቱ"

    elif data == "menu_health":
        text = (
            f"🏥 *TISSIR HEALTH & CPD* ({user_name})\n\n"
            "• ለጤና ባለሙያዎች የሚሆኑ የ CPD ስልጠና መረጃዎች፣ ሙያዊ ሃብቶች እና ተዛማጅ አገልግሎቶች።\n"
            "• ጥያቄ ሲልኩ፦ ሙያዎን፣ የሚፈልጉትን ስልጠና/ርዕስ እና አስፈላጊ ዝርዝር ይጻፉ።"
        )
        url = f"{BASE_URL}/#health"
        btn_text = "🌐 Health & CPD ገጽ ይክፈቱ"

    elif data == "menu_market":
        text = (
            f"🛒 *TISSIR MARKET* ({user_name})\n\n"
            "• ምርቶችንና አገልግሎቶችን በቀላሉ የመግዛትና የመሸጥ መረጃ ማዕከል።\n"
            "• ማስታወቂያ/ፍላጎት ሲልኩ፦ የዕቃው/አገልግሎቱ ስም፣ ሁኔታ፣ ዋጋ እና የሚገኙበትን ቦታ ይጥቀሱ።"
        )
        url = f"{BASE_URL}/#market"
        btn_text = "🌐 TISSIR Market ገጽ ይክፈቱ"

    elif data == "menu_ads":
        text = (
            f"📢 *ADVERTISE WITH US* ({user_name})\n\n"
            "• ድርጅትዎን፣ ምርትዎን፣ አገልግሎትዎን ወይም ማስታወቂያዎን በ TISSIR HUB ለማስተዋወቅ።\n"
            "• ሲያነጋግሩን፦ የማስታወቂያውን ዓይነት፣ የሚፈልጉትን ቆይታ እና የመገናኛ መረጃ ያስቀምጡ።"
        )
        url = f"{BASE_URL}/#advertise"
        btn_text = "🌐 Advertise ገጽ ይክፈቱ"

    else:
        bot.send_message(chat_id, "እባክዎ ከሜኑ ውስጥ አንድ አማራጭ ይምረጡ።", reply_markup=build_main_menu())
        return

    bot.send_message(
        chat_id,
        text,
        parse_mode="Markdown",
        reply_markup=build_service_markup(url, btn_text)
    )

def run_bot():
    bot.infinity_polling(allowed_updates=["message", "callback_query"])

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
    
