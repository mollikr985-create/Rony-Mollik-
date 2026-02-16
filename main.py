import telebot
import google.generativeai as genai

# আপনার তথ্যগুলো এখানে সেট করা হলো
BOT_TOKEN = "8442556344:AAGiLXiu3VZDUmR99q2AB6xEco5jTDbuW5o"
AI_API_KEY = "AIzaSyB04GZhuznA_wKd5Z6hTt33TMq8wfcbgRw"

genai.configure(api_key=AI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "বট সচল আছে! আমি আপনাকে কীভাবে সাহায্য করতে পারি?")

@bot.message_handler(func=lambda message: True)
def get_ai_response(message):
    try:
        response = model.generate_content(message.text)
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, "দুঃখিত, কোনো সমস্যা হয়েছে।")

bot.polling()
