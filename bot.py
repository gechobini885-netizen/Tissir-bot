import os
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
        "🌟 *እንኳን ወደ TISSIR HUB በደህና መጡ!*\n\n"
        "የሚፈልጉትን አገልግሎት ከታች ካሉት አዝራሮች ይምረጡ።"
    )

def format_member_mention(member):
    first_name = member.first_name or "አዲስ አባል"
    safe_name = first_name.replace("[", "").replace("]", "")
    if member.id:
        return f"[{safe_name}](tg://user?id={member.id})"
    return f"*{safe_name}*"

def new_member_welcome_text(member):
    mention = format_member_mention(member)
    return (
        f"🎉 *እንኳን ወደ TISSIR HUB በደህና መጡ {mention}!*\n\n"
        "የሚፈልጉትን አገልግሎት ከታች ባሉት አዝራሮች ይምረጡ ወይም `/menu` ይላኩ።\n\n"
        "📩 አድሚን:\n"
        f"👉 {ADMIN_URL}\n"
        f"📞 ስልክ: {ADMIN_PHONE}"
    )

TRANSPORT_AGENCY_TEXT = (
    "🌍 *WELCOME TO TISSIR AGENCY*\n\n"
    "*Your Request, Our Connection!*\n\n"
    "ከየትም ሆነው የሚፈልጉትን እናመቻችልዎታለን!\n\n"
    "እንኳን ወደ TISSIR AGENCY በደህና መጡ!\n\n"
    "TISSIR AGENCY በመላው ኢትዮጵያ ከአንድ ከተማ ሆነው በሌላ ከተማ ያሉ የተለያዩ አገልግሎቶችን እንዲያገኙ የሚያገናኝና የሚያመቻች የአገልግሎት መድረክ ነው።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "🌐 *1. የምናመቻቻቸው አገልግሎቶች*\n\n"
    "🏨 *Hotel & Accommodation*\n"
    "- የሆቴልና የመኝታ ቦታ መፈለግና ማስያዝ\n\n"
    "🛺 *Transport Services*\n"
    "- ባጃጅና የተለያዩ የትራንስፖርት አማራጮችን ማገናኘት\n\n"
    "📦 *Shopping & Delivery*\n"
    "- እቃ መፈለግ፣ መግዛትና ማጓጓዝ ማመቻቸት\n\n"
    "🤝 *Agency & Representation*\n"
    "- የውክልናና የተለያዩ ሕጋዊ ጉዳዮችን ማመቻቸት\n\n"
    "📍 *City-to-City Services*\n"
    "- በሌሎች ከተሞች ያሉ አገልግሎቶችን መፈለግና ማገናኘት\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📌 *2. እንዴት ይጠቀማሉ?*\n\n"
    "1️⃣ የሚፈልጉትን አገልግሎት በግልጽ ይግለጹ።\n\n"
    "2️⃣ አገልግሎቱን የሚፈልጉበትን ከተማ ይግለጹ።\n\n"
    "3️⃣ የሚፈልጉትን ቀን፣ ጊዜና ሌሎች አስፈላጊ ዝርዝሮች ይላኩ።\n\n"
    "4️⃣ TISSIR AGENCY ተስማሚ አማራጮችን እንዲያገኙ ያግዝዎታል።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "🌍 *3. የአገልግሎታችን ወሰን*\n\n"
    "TISSIR AGENCY በመላው ኢትዮጵያ ያሉ ከተሞችንና አገልግሎት ሰጪዎችን ለማገናኘት ይሰራል።\n\n"
    "ከአዲስ አበባ እስከ ክልል ከተሞች፤ ከአንድ አካባቢ ወደ ሌላ አካባቢ።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📩 *4. ለተጨማሪ መረጃ፣ ጥያቄና ትብብር*\n\n"
    "የTISSIR HUB Admin ያነጋግሩ፦\n\n"
    "👉 https://t.me/Ged19Ta\n"
    "📞 ስልክ: 0904301401\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "⚠️ *አስፈላጊ ማሳሰቢያ*\n\n"
    "TISSIR AGENCY የማገናኛና የማመቻቸት አገልግሎት መድረክ ነው። የሚቀርቡ አገልግሎቶች በአግባቡ ፈቃድ ባገኙ አገልግሎት ሰጪዎች ይከናወናሉ። የውክልናና የሕጋዊ ጉዳዮች አገልግሎቶችም በሕጉ መሠረት ይፈጸማሉ።\n\n"
    "*TISSIR AGENCY*\n\n"
    "🌍 *Your Request, Our Connection!*\n"
    "*Connecting Cities, Services & People Across Ethiopia.*"
)

JOBS_TEXT = (
    "💼 *WELCOME TO TISSIR JOBS*\n\n"
    "*Connecting People with Career Opportunities*\n\n"
    "እንኳን ወደ TISSIR JOBS በደህና መጡ!\n\n"
    "TISSIR JOBS ሥራ ፈላጊዎችን፣ ሠራተኞችንና ቀጣሪ ተቋማትን በማገናኘት የተለያዩ የሥራ ዕድሎችን ለማሳወቅና የሙያ እድገትን ለማበረታታት የተዘጋጀ የሥራ ዕድል ማገናኛ መድረክ ነው።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "💼 *1. ዋና ዋና አገልግሎቶቻችን*\n\n"
    "🔹 *JOB VACANCY | የሥራ ማስታወቂያ*\n"
    "የተለያዩ የሥራ ማስታወቂያዎችን ማጋራትና ሥራ ፈላጊዎችን ከቀጣሪ ተቋማት ጋር ማገናኘት።\n\n"
    "🔹 *JOB TRANSFER | የሥራ ዝውውር*\n"
    "የሥራ ዝውውር ፍላጎት ያላቸውን ሠራተኞች ተመሳሳይ ፍላጎት ካላቸው ሠራተኞች ጋር ማገናኘት።\n\n"
    "🔹 *CAREER OPPORTUNITIES | የሙያ ዕድሎች*\n"
    "የሙያ እድገት፣ ስልጠናና አዳዲስ የሥራ ዕድሎችን ማሳወቅ።\n\n"
    "🔹 *EMPLOYER CONNECTION | ቀጣሪና ሠራተኛ ማገናኘት*\n"
    "ቀጣሪ ተቋማትን ከተስማሚ የሥራ እጩዎች ጋር ማገናኘት።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📌 *2. እንዴት ይጠቀማሉ?*\n\n"
    "🧑‍💼 *ሥራ ፈላጊ ከሆኑ፦*\n"
    "1️⃣ የትምህርት ደረጃዎንና የሙያ ዘርፍዎን ይግለጹ።\n"
    "2️⃣ የሚፈልጉትን የሥራ ዓይነት ይጻፉ።\n"
    "3️⃣ የሚፈልጉበትን ከተማ ይግለጹ።\n\n"
    "🔄 *የሥራ ዝውውር ከፈለጉ፦*\n"
    "1️⃣ አሁን የሚሠሩበትን ከተማና ተቋም ይግለጹ።\n"
    "2️⃣ መዛወር የሚፈልጉበትን ቦታ ይጻፉ።\n"
    "3️⃣ የዝውውር ፍላጎትዎን ይግለጹ።\n\n"
    "🏢 *ቀጣሪ ተቋም ከሆኑ፦*\n"
    "1️⃣ የተቋሙን ስም ይግለጹ።\n"
    "2️⃣ የሚፈልጉትን የሠራተኛ ዓይነት ይጻፉ።\n"
    "3️⃣ የሥራ መስፈርቶችንና የማመልከቻ መንገዱን ይግለጹ።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "🌍 *3. የአገልግሎታችን ወሰን*\n\n"
    "TISSIR JOBS በመላው ኢትዮጵያ ያሉ ሥራ ፈላጊዎችንና ቀጣሪ ተቋማትን ለማገናኘት ይሰራል።\n\n"
    "ከአዲስ አበባ እስከ ክልል ከተሞች፤ ለሁሉም የሙያ ዘርፎችና የሥራ እድሎች።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📩 *4. ለተጨማሪ መረጃ፣ ለሥራ ማስታወቂያና ለዝውውር ጥያቄ*\n\n"
    "የTISSIR HUB Admin ያነጋግሩ፦\n\n"
    "👉 https://t.me/Ged19Ta\n"
    "📞 ስልክ: 0904301401\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "⚠️ *አስፈላጊ ማሳሰቢያ*\n\n"
    "የሥራ ማስታወቂያዎችና የዝውውር ጥያቄዎች ከመታተማቸው በፊት የመረጃ ማረጋገጫ ይደረግባቸዋል።\n\n"
    "TISSIR JOBS የሥራ ዕድሎችን የሚያገናኝ መድረክ እንጂ የቅጥር ወይም የዝውውር ውሳኔ ሰጪ ተቋም አይደለም። ሥራ ፈላጊዎች ማመልከቻ ከማቅረባቸው በፊት የተቋሙንና የሥራ ማስታወቂያውን ትክክለኛነት ያረጋግጡ።\n\n"
    "*TISSIR JOBS*\n\n"
    "💼 *Connecting Careers, Creating Opportunities!*\n"
    "*Your Career, Our Connection.*"
)

HEALTH_CPD_TEXT = (
    "🏥🎓 *WELCOME TO TISSIR HEALTH & CPD*\n\n"
    "*Connecting People with Healthcare & Professionals with Learning*\n\n"
    "እንኳን ወደ TISSIR HEALTH & CPD በደህና መጡ!\n\n"
    "TISSIR HEALTH & CPD ማህበረሰቡን ከተለያዩ የጤና አገልግሎት ሰጪዎች ጋር፣ እንዲሁም የጤና ባለሙያዎችን ከተፈቀዱ የቀጣይ ሙያዊ እድገት (CPD) ስልጠናዎች ጋር ለማገናኘት የተቋቋመ መድረክ ነው።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "🏥 *1. TISSIR HEALTH | የጤና አገልግሎት*\n\n"
    "የሚከተሉትን አገልግሎቶች እናገናኛለን፦\n\n"
    "🔹 Hospitals, Clinics & Specialist Doctors\n"
    "🔹 Medical Laboratories\n"
    "🔹 Ultrasound, CT Scan & MRI Centers\n"
    "🔹 Pharmacies\n"
    "🔹 Home Healthcare Services\n"
    "🔹 Ambulance Services\n"
    "🔹 Medical Appointment Assistance\n\n"
    "🎓 *2. TISSIR CPD | ሙያዊ እድገትና ስልጠና*\n\n"
    "ለጤና ባለሙያዎች የሚከተሉትን እድሎች እናቀርባለን፦\n\n"
    "🔹 Accredited CPD Training Opportunities\n"
    "🔹 Online & Face-to-Face Trainings\n"
    "🔹 Medical Laboratory Training\n"
    "🔹 Nursing & Midwifery Training\n"
    "🔹 Pharmacy Training\n"
    "🔹 Public Health & Medical/Health Officer Training\n"
    "🔹 Professional Development Opportunities\n"
    "🔹 CPD Registration Assistance\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📌 *እንዴት ይጠቀማሉ?*\n\n"
    "1️⃣ የሚፈልጉትን የጤና አገልግሎት ወይም የCPD ስልጠና ይግለጹ።\n\n"
    "2️⃣ ያሉበትን ከተማ ወይም አካባቢ ይጻፉ።\n\n"
    "3️⃣ TISSIR HUB ተስማሚ የአገልግሎት ወይም የስልጠና አቅራቢ መረጃ እንዲያገኙ ያግዝዎታል።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📩 *ለተጨማሪ መረጃ፣ ጥያቄና ትብብር*\n\n"
    "የTISSIR HUB Admin ያነጋግሩ፦\n\n"
    "👉 https://t.me/Ged19Ta\n"
    "📞 ስልክ: 0904301401\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "⚠️ *አስፈላጊ ማሳሰቢያ*\n\n"
    "TISSIR HEALTH & CPD የማገናኛና የመረጃ ማቅረቢያ መድረክ ነው። በቀጥታ የሕክምና ምርመራ፣ ሕክምና ወይም የመድኃኒት ሽያጭ አያከናውንም።\n\n"
    "የCPD ክሬዲትና ሰርተፊኬት የሚሰጡት ተገቢውን ፈቃድ ባገኙ አቅራቢዎች ብቻ ነው።\n\n"
    "*TISSIR HUB – Connecting People, Services & Opportunities.*"
)

MARKET_TEXT = (
    "🛒 *WELCOME TO TISSIR MARKET*\n\n"
    "*Your Market, Your Connection!*\n\n"
    "*ትስስር ገበያ – ገዢና ሻጭን እናገናኛለን!*\n\n"
    "እንኳን ወደ TISSIR MARKET በደህና መጡ!\n\n"
    "TISSIR MARKET በመላው ኢትዮጵያ ያሉ ገዢዎችንና ሻጮችን በማገናኘት የተለያዩ ምርቶችንና አገልግሎቶችን ለመግዛትና ለመሸጥ የሚያመቻች የገበያ ማገናኛ መድረክ ነው።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📦 *1. የምናቀርባቸው የገበያ ዘርፎች*\n\n"
    "🔹 ልብስ፣ ጫማና የፋሽን እቃዎች\n"
    "🔹 ሞባይል ስልኮችና ኤሌክትሮኒክስ\n"
    "🔹 የቤትና የቢሮ እቃዎች\n"
    "🔹 የግብርርና ምርቶች\n"
    "🔹 የእንስሳት ግብይት\n"
    "🔹 ተሽከርካሪዎችና መለዋወጫዎች\n"
    "🔹 የቤት፣ የመሬትና የንግድ ቦታ ማስታወቂያዎች\n"
    "🔹 ሌሎች ሕጋዊ ምርቶችና አገልግሎቶች\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "🤝 *2. እንዴት ይጠቀማሉ?*\n\n"
    "🧑‍💼 *ሻጭ ከሆኑ፦*\n\n"
    "1️⃣ የሚሸጡትን እቃ ግልጽ ፎቶ ይላኩ።\n"
    "2️⃣ የእቃውን ስምና ዝርዝር መረጃ ይጻፉ።\n"
    "3️⃣ የሽያጭ ዋጋውን ይግለጹ።\n"
    "4️⃣ ያሉበትን ከተማና የመገናኛ መረጃ ያስቀምጡ።\n\n"
    "🛍️ *ገዢ ከሆኑ፦*\n\n"
    "1️⃣ የሚፈልጉትን ምርት ይግለጹ።\n"
    "2️⃣ የሚፈልጉበትን ከተማ ይጻፉ።\n"
    "3️⃣ የዋጋ ግምትዎን ይግለጹ።\n"
    "4️⃣ TISSIR MARKET ተስማሚ ሻጭ እንዲያገኙ ያግዝዎታል።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "🌍 *3. የአገልግሎታችን ወሰን*\n\n"
    "TISSIR MARKET በመላው ኢትዮጵያ ያሉ ገዢዎችንና ሻጮችን ለማገናኘት ይሰራል።\n\n"
    "ከአዲስ አበባ እስከ ክልል ከተሞች፣ ከአንድ አካባቢ ወደ ሌላ አካባቢ።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📩 *4. ለማስታወቂያ፣ ለግብይትና ለተጨማሪ መረጃ*\n\n"
    "የTISSIR HUB Admin ያነጋግሩ፦\n\n"
    "👉 https://t.me/Ged19Ta\n"
    "📞 ስልክ: 0904301401\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "⚠️ *አስፈላጊ ማሳሰቢያ*\n\n"
    "TISSIR MARKET ገዢና ሻጭን የሚያገናኝ የገበያ መድረክ ነው። ቀጥተኛ ሽያጭና ግዢ አያከናውንም።\n\n"
    "ከግብይት በፊት የምርቱን ጥራት፣ ሁኔታ፣ ዋጋና የሻጩን ታማኝነት ያረጋግጡ። ክፍያ ከመፈጸምዎ በፊት ተገቢውን ጥንቃቄ ያድርጉ።\n\n"
    "*TISSIR MARKET*\n"
    "*Connecting Buyers & Sellers Across Ethiopia.*\n\n"
    "🛒 *Your Market, Your Connection!*"
)

ADVERTISE_TEXT = (
    "📢 *ADVERTISE WITH US – TISSIR HUB*\n\n"
    "*Grow Your Reach, Connect with Your Audience!*\n\n"
    "ንግድዎን፣ አገልግሎትዎን ወይም ማስታወቂያዎን በTISSIR HUB ያስተዋውቁ!\n\n"
    "TISSIR HUB ንግዶች፣ ተቋማት፣ አገልግሎት ሰጪዎችና ግለሰቦች መልዕክታቸውን ለተገቢው ተመልካች በቀላሉ እንዲያደርሱ የሚያግዝ የማስታወቂያና ግንኙነት መድረክ ነው።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📣 *1. የማስታወቂያ አማራጮቻችን*\n\n"
    "🔹 *Business & Brand Promotion*\n"
    "የንግድ ተቋማት፣ ሱቆች፣ ሆቴሎችና አገልግሎት ሰጪዎች ማስተዋወቂያ\n\n"
    "🔹 *Product & Market Ads*\n"
    "የምርትና የገበያ ማስታወቂያዎች\n\n"
    "🔹 *Vacancy & Training Announcements*\n"
    "የሥራ ማስታወቂያዎች፣ ስልጠናዎችና የዝውውር ጥሪዎች\n\n"
    "🔹 *Health & Service Highlights*\n"
    "የጤና፣ የትራንስፖርትና የኤጀንሲ አገልግሎት ማስተዋወቂያዎች\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📌 *2. እንዴት ማስተዋወቅ ይቻላል?*\n\n"
    "1️⃣ ማስታወቂያ የሚፈልጉትን ምርት ወይም አገልግሎት ይግለጹ።\n\n"
    "2️⃣ የማስታወቂያውን ጽሁፍ፣ ፎቶ ወይም ዝርዝር መረጃ ያዘጋጁ።\n\n"
    "3️⃣ የሚፈልጉትን ቆይታና ዝርዝር ሁኔታ ይጠይቁ።\n\n"
    "4️⃣ TISSIR HUB ተስማሚ የማስታወቂያ አማራጭ ያመቻችልዎታል።\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "📩 *3. ለማስታወቂያ ጥያቄና ትብብር*\n\n"
    "የTISSIR HUB Admin ያነጋግሩ፦\n\n"
    "👉 https://t.me/Ged19Ta\n"
    "📞 ስልክ: 0904301401\n\n"
    "━━━━━━━━━━━━━━\n\n"
    "⚠️ *አስፈላጊ ማሳሰቢያ*\n\n"
    "የሚቀርቡ ማስታወቂያዎች ሕጋዊና ተገቢነታቸው የተረጋገጠ መሆን አለባቸው። TISSIR HUB ለማስታወቂያዎች ይዘትና ግብይት ተገቢውን ጥንቃቄ ማድረግን ያበረታታል።\n\n"
    "*TISSIR HUB*\n\n"
    "📢 *Your Brand, Our Connection!*"
)

@bot.message_handler(content_types=["new_chat_members"])
def greet_new_members(message):
    for member in message.new_chat_members:
        if member.is_bot and member.username and member.username.lower() == "tssir_bot":
            continue
        bot.send_message(
            message.chat.id,
            new_member_welcome_text(member),
            parse_mode="Markdown",
            reply_markup=build_service_menu(),
            disable_web_page_preview=True,
        )

@bot.message_handler(commands=["start", "menu"])
def send_menu(message):
    bot.send_message(
        message.chat.id,
        welcome_text(),
        parse_mode="Markdown",
        reply_markup=build_service_menu(),
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("menu_"))
def handle_menu_callback(call):
    chat_id = call.message.chat.id
    data = call.data

    if data == "menu_transport":
        text = TRANSPORT_AGENCY_TEXT
        btn_text = "💬 Admin ያነጋግሩ (Transport & Agency)"

    elif data == "menu_job":
        text = JOBS_TEXT
        btn_text = "💬 Admin ያነጋግሩ (Jobs)"

    elif data == "menu_health":
        text = HEALTH_CPD_TEXT
        btn_text = "💬 Admin ያነጋግሩ (Health & CPD)"

    elif data == "menu_market":
        text = MARKET_TEXT
        btn_text = "💬 Admin ያነጋግሩ (Market)"

    elif data == "menu_ads":
        text = ADVERTISE_TEXT
        btn_text = "💬 Admin ያነጋግሩ (Advertise)"

    else:
        bot.answer_callback_query(call.id, "አማራጭ አልተገኘም")
        return

    detail_markup = InlineKeyboardMarkup(row_width=1)
    detail_markup.add(
        InlineKeyboardButton(btn_text, url=ADMIN_URL),
        InlineKeyboardButton("⬅️ ወደ ዋናው ሜኑ ተመለስ", callback_data="back_main"),
    )

    bot.answer_callback_query(call.id)
    bot.send_message(
        chat_id,
        text,
        parse_mode="Markdown",
        reply_markup=detail_markup,
        disable_web_page_preview=True,
    )

@bot.callback_query_handler(func=lambda call: call.data == "back_main")
def back_to_main_menu(call):
    bot.answer_callback_query(call.id)
    bot.send_message(
        call.message.chat.id,
        welcome_text(),
        parse_mode="Markdown",
        reply_markup=build_service_menu(),
    )

def run_bot():
    bot.infinity_polling(skip_pending=True)

if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
    run_bot()
                                  
