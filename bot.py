import os
import time
import threading
from flask import Flask
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

ADMIN_URL = "https://t.me/Ged19Ta"
ADMIN_PHONE = "0904301401"

app = Flask(__name__)

@app.route("/")
def home():
    return "TISSIR HUB Bot is running"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

def build_service_menu():
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("🚕 TISSIR TRANSPORT & AGENCY", callback_data="menu_transport"),
        InlineKeyboardButton("💼 TISSIR JOBS", callback_data="menu_job"),
        InlineKeyboardButton("🩺 TISSIR HEALTH & CPD", callback_data="menu_health"),
        InlineKeyboardButton("🛒 TISSIR MARKET", callback_data="menu_market"),
        InlineKeyboardButton("📢 Advertise With Us", callback_data="menu_ads"),
    )
    return markup

def welcome_text():
    return (
        "🌟 እንኳን ወደ TISSIR HUB በደህና መጡ!\n\n"
        "የሚፈልጉትን አገልግሎት ከታች ካሉት አዝራሮች ይምረጡ።\n\n"
        "📩 አድሚን:\n"
        f"👉 {ADMIN_URL}\n"
        f"📞 ስልክ: {ADMIN_PHONE}"
    )

def new_member_welcome_text(member):
    name = member.first_name or "አዲስ አባል"
    return (
        f"🎉 እንኳን ወደ TISSIR HUB በደህና መጡ፣ {name}!\n\n"
        "የሚፈልጉትን አገልግሎት ከታች ባሉት አዝራሮች ይምረጡ ወይም /menu ይላኩ።\n\n"
        "📩 አድሚን:\n"
        f"👉 {ADMIN_URL}\n"
        f"📞 ስልክ: {ADMIN_PHONE}"
    )

TRANSPORT_AGENCY_TEXT = (
    "🌍 WELCOME TO TISSIR AGENCY\n\n"
    "Your Request, Our Connection!\n\n"
    "ከየትም ሆነው የሚፈልጉትን እናመቻችልዎታለን!\n\n"
    "እንኳን ወደ TISSIR AGENCY በደህና መጡ!\n\n"
    "TISSIR AGENCY በመላው ኢትዮጵያ ከአንድ ከተማ ሆነው በሌላ ከተማ ያሉ የተለያዩ አገልግሎቶችን እንዲያገኙ የሚያገናኝና የሚያመቻች የአገልግሎት መድረክ ነው።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "🌐 1. የምናመቻቻቸው አገልግሎቶች\n\n"
    "🏨 Hotel & Accommodation\n"
    "- የሆቴልና የመኝታ ቦታ መፈለግና ማስያዝ\n\n"
    "🛺 Transport Services\n"
    "- ባጃጅና የተለያዩ የትራንስፖርት አማራጮችን ማገናኘት\n\n"
    "📦 Shopping & Delivery\n"
    "- እቃ መፈለግ፣ መግዛትና ማጓጓዝ ማመቻቸት\n\n"
    "🤝 Agency & Representation\n"
    "- የውክልናና የተለያዩ ሕጋዊ ጉዳዮችን ማመቻቸት\n\n"
    "📍 City-to-City Services\n"
    "- በሌሎች ከተሞች ያሉ አገልግሎቶችን መፈለግና ማገናኘት\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📌 2. እንዴት ይጠቀማሉ?\n\n"
    "1️⃣ የሚፈልጉትን አገልግሎት በግልጽ ይግለጹ።\n\n"
    "2️⃣ አገልግሎቱን የሚፈልጉበትን ከተማ ይግለጹ።\n\n"
    "3️⃣ የሚፈልጉትን ቀን፣ ጊዜና ሌሎች አስፈላጊ ዝርዝሮች ይላኩ።\n\n"
    "4️⃣ TISSIR AGENCY ተስማሚ አማራጮችን እንዲያገኙ ያግዝዎታል።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "🌍 3. የአገልግሎታችን ወሰን\n\n"
    "TISSIR AGENCY በመላው ኢትዮጵያ ያሉ ከተሞችንና አገልግሎት ሰጪዎችን ለማገናኘት ይሰራል።\n\n"
    "ከአዲስ አበባ እስከ ክልል ከተሞች፤ ከአንድ አካባቢ ወደ ሌላ አካባቢ።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📩 4. ለተጨማሪ መረጃ፣ ጥያቄና ትብብር\n\n"
    "የTISSIR HUB Admin ያነጋግሩ፦\n\n"
    f"👉 {ADMIN_URL}\n"
    f"📞 ስልክ: {ADMIN_PHONE}\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "⚠️ አስፈላጊ ማሳሰቢያ\n\n"
    "TISSIR AGENCY የማገናኛና የማመቻቸት አገልግሎት መድረክ ነው። የሚቀርቡ አገልግሎቶች በአግባቡ ፈቃድ ባገኙ አገልግሎት ሰጪዎች ይከናወናሉ። የውክልናና የሕጋዊ ጉዳዮች አገልግሎቶችም በሕጉ መሠረት ይፈጸማሉ።\n\n"
    "TISSIR AGENCY\n\n"
    "🌍 Your Request, Our Connection!\n"
    "Connecting Cities, Services & People Across Ethiopia."
)

JOBS_TEXT = (
    "💼 WELCOME TO TISSIR JOBS\n\n"
    "Connecting People with Career Opportunities\n\n"
    "እንኳን ወደ TISSIR JOBS በደህና መጡ!\n\n"
    "TISSIR JOBS ሥራ ፈላጊዎችን፣ ሠራተኞችንና ቀጣሪ ተቋማትን በማገናኘት የተለያዩ የሥራ ዕድሎችን ለማሳወቅና የሙያ እድገትን ለማበረታታት የተዘጋጀ የሥራ ዕድል ማገናኛ መድረክ ነው።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "💼 1. ዋና ዋና አገልግሎቶቻችን\n\n"
    "🔹 JOB VACANCY | የሥራ ማስታወቂያ\n"
    "የተለያዩ የሥራ ማስታወቂያዎችን ማጋራትና ሥራ ፈላጊዎችን ከቀጣሪ ተቋማት ጋር ማገናኘት።\n\n"
    "🔹 JOB TRANSFER | የሥራ
