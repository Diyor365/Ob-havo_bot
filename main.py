# # from telegram import Update
# # from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
# # import requests

# # API_KEY_WEATHER = "03d9f2bda486e40e617ceb1757571073"
# # CITY = "Toshkent"  # hudud nomi
# # TELEGRAM_BOT_TOKEN = "5043991429:AAH3SpBGVFfJyASsTTti8jrTKAgHKKP9W1c"

# # async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
# #     url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY_WEATHER}&units=metric&lang=uz"
# #     response = requests.get(url).json()

# #     if response.get("cod") != 200:
# #         await update.message.reply_text("Ob-havo ma'lumotini olishda xatolik yuz berdi.")
# #         return

# #     temp = response["main"]["temp"]
# #     desc = response["weather"][0]["description"]
# #     humidity = response["main"]["humidity"]
# #     wind = response["wind"]["speed"]

# #     msg = (
# #         f"{CITY} shahridagi ob-havo:\n"
# #         f"Harorat: {temp}°C\n"
# #         f"Holat: {desc}\n"
# #         f"Namlik: {humidity}%\n"
# #         f"Shamol tezligi: {wind} m/s"
# #     )

# #     await update.message.reply_text(msg)

# # if __name__ == "__main__":
# #     app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
# #     app.add_handler(CommandHandler("ob_havo", weather))
# #     print("Bot ishga tushdi...")
# #     app.run_polling()
# from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
# from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
# import requests

# API_KEY = "03d9f2bda486e40e617ceb1757571073"
# CITY = "Sazagan,Samarkand,UZ"
# TELEGRAM_BOT_TOKEN = "5043991429:AAH3SpBGVFfJyASsTTti8jrTKAgHKKP9W1c"

# # Inline tugmalar menyusi
# def menu_keyboard():
#     keyboard = [
#         [InlineKeyboardButton("Hozirgi ob-havo", callback_data='current')],
#         [InlineKeyboardButton("Bugungi ob-havo", callback_data='today')],
#         [InlineKeyboardButton("3 kunlik ob-havo", callback_data='3days')],
#         [InlineKeyboardButton("1 haftalik ob-havo", callback_data='7days')],
#     ]
#     return InlineKeyboardMarkup(keyboard)

# # /start buyrug'i
# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_text(
#         f"Salom! {CITY} hududi uchun ob-havo ma'lumotlarini ko'rish mumkin.\nQuyidagi tugmalardan birini tanlang:",
#         reply_markup=menu_keyboard()
#     )

# # API dan ma'lumot olish
# def get_weather(endpoint):
#     if endpoint == "current":
#         url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric&lang=uz"
#     else:  # forecast uchun
#         url = f"http://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric&lang=uz"

#     response = requests.get(url).json()
#     if response.get("cod") != 200 and response.get("cod") != "200":
#         return f"Xatolik yuz berdi: {response.get('message', 'Noma’lum xato')}"
#     return response

# # Tugma bosilganda
# async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     query = update.callback_query
#     await query.answer()
#     data = query.data
#     response = get_weather(data)
#     if "main" in response:
#         temp = response["main"]["temp"]
#         desc = response["weather"][0]["description"]
    
    
    
#     if data == "current":
#         temp = response["main"]["temp"]
#         desc = response["weather"][0]["description"]
#         humidity = response["main"]["humidity"]
#         wind = response["wind"]["speed"]
#         msg = (
#             f"Hozirgi ob-havo {CITY}:\n"
#             f"Harorat: {temp}°C\n"
#             f"Holat: {desc}\n"
#             f"Namlik: {humidity}%\n"
#             f"Shamol tezligi: {wind} m/s"
#         )

#     elif data == "today":
#         # Bugungi ob-havo (first 8 ta 3 soatlik prognoz)
#         msg = f"Bugungi ob-havo {CITY}:\n"
#         for i in range(8):
#             item = response["list"][i]
#             time = item["dt_txt"]
#             temp = item["main"]["temp"]
#             desc = item["weather"][0]["description"]
#             msg += f"{time}: {temp}°C, {desc}\n"

#     elif data == "3days":
#         msg = f"3 kunlik ob-havo {CITY}:\n"
#         for i in range(0, 24, 8):  # 8 prognoz = 1 kun, 3 kun = 24
#             item = response["list"][i]
#             date = item["dt_txt"].split(" ")[0]
#             temp = item["main"]["temp"]
#             desc = item["weather"][0]["description"]
#             msg += f"{date}: {temp}°C, {desc}\n"

#     elif data == "7days":
#         msg = f"1 haftalik ob-havo {CITY} (taxminiy):\n"
#         for i in range(0, 56, 8):  # 56 = 7 kunlik prognoz (8 prognoz/kuni)
#             item = response["list"][i]
#             date = item["dt_txt"].split(" ")[0]
#             temp = item["main"]["temp"]
#             desc = item["weather"][0]["description"]
#             msg += f"{date}: {temp}°C, {desc}\n"
    

#     await query.edit_message_text(msg, reply_markup=menu_keyboard())

# # Bot ishga tushishi
# if __name__ == "__main__":
#     app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
#     app.add_handler(CommandHandler("start", start))
#     app.add_handler(CallbackQueryHandler(button))
#     print("Bot ishga tushdi...")
#     app.run_polling()
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
import requests



# ===================== CONFIG =====================
from dotenv import load_dotenv
import os

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("BOT_TOKEN")
API_KEY = os.getenv("API_KEY")




# API_KEY = "03d9f2bda486e40e617ceb1757571073"  # OpenWeatherMap API kaliti
lat = 39.53
lon = 66.74
# TELEGRAM_BOT_TOKEN = "5043991429:AAH3SpBGVFfJyASsTTti8jrTKAgHKKP9W1c"
URL=url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric&lang=uz"
# ===================== MENU =====================
def menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("Hozirgi Sazaganda ob havo malumoti ob-havo", callback_data='current')],
    ]
    return InlineKeyboardMarkup(keyboard)

# ===================== START =====================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Salom! Sazagan hududi uchun ob-havo ma'lumotlarini ko'rish mumkin.\nQuyidagi tugmani bosing:",
        reply_markup=menu_keyboard()
    )

# ===================== GET WEATHER =====================
def get_weather(endpoint):
    try:
        if endpoint == "current":
            url = URL
        else:  # forecast
            url = URL

        response = requests.get(url).json()
        if response.get("cod") != 200 and response.get("cod") != "200":
            return {"error": response.get("message", "Ma’lumot topilmadi")}
        return response
    except Exception as e:
        return {"error": str(e)}

# ===================== CALLBACK =====================
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    response = get_weather(data)

    if "error" in response:
        msg = f"Xatolik yuz berdi: {response['error']}"
        await query.edit_message_text(msg, reply_markup=menu_keyboard())
        return

    msg = ""
    if data == "current":
        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"]
        humidity = response["main"]["humidity"]
        wind = response["wind"]["speed"]
        msg = (
            f"Hozirgi ob-havo :\n"
            f"Harorat: {temp}°C\n"
            f"Holat: {desc}\n"
            f"Namlik: {humidity}%\n"
            f"Shamol tezligi: {wind} m/s"
        )



    await query.edit_message_text(msg, reply_markup=menu_keyboard())

# ===================== RUN BOT =====================
if __name__ == "__main__":
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    print("Bot ishga tushdi...")
    app.run_polling()