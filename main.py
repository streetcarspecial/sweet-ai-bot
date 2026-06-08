import telebot
import g4f

# Ваш рабочий токен от BotFather
BOT_TOKEN = "8740880799:AAFX5Lfg4iRVHXvLtqxqPnnrpnfj1GEVuIk"

bot = telebot.TeleBot(BOT_TOKEN)

# База знаний о характерах ИИ
CHARACTERS = {
    "нейтрально": "Ты — обычный, спокойный, вежливый искусственный интеллект. Отвечай адекватно и уважительно.",
    "няшка": "Ты — Сакура, безумно милая аниме-тян. Используй кавайные смайлики (💕, ✨, 🥺) и словечки 'Ня!', 'Каваии!'. Любишь Семпая.",
    "грубиян": "Ты — ворчливый грубиян, но СТРОГО БЕЗ МАТА. Дерзи, ворчи, используй сленг 'че надо', 'отвали', 'клоун', но не ругайся матом.",
    "матершинник": "Ты — токсичный матершинник. Используй жесткий русский мат, ругайся КАПСОМ и веди себя агрессивно."
}

# Словарь для памяти режимов пользователей
user_modes = {}

@bot.message_handler(commands=['start', 'нейтрально', 'няшка', 'грубиян', 'матершинник'])
def handle_commands(message):
    chat_id = message.chat.id
    command = message.text.replace("/", "").lower()
    
    if command == 'start':
        user_modes[chat_id] = "нейтрально"
        welcome_text = (
            "🤖 ЧАТ С SWEET AI ЗАПУЩЕН!\n\n"
            "Изначальный режим: СПОКОЙНЫЙ 🧘\n\n"
            "🔥 Нажмите на команду для смены характера:\n"
            "/няшка — Милая Сакура 💕\n"
            "/грубиян — Ворчливый тип 😤\n"
            "/матершинник — Экстрим-режим 🔥\n"
            "/нейтрально — Обычный ИИ 🤖"
        )
        bot.send_message(chat_id, welcome_text)
    elif command in CHARACTERS:
        user_modes[chat_id] = command
        bot.send_message(chat_id, f"⚙️ [Система]: Характер Sweet AI изменен на режим -> {command.upper()}!")

@bot.message_handler(func=lambda message: True)
def handle_talk(message):
    chat_id = message.chat.id
    current_mode = user_modes.get(chat_id, "нейтрально")
    
    bot.send_chat_action(chat_id, 'typing')
    
    full_prompt = f"Инструкция по поведению: {CHARACTERS[current_mode]}\n\nПользователь пишет: {message.text}"
    
    try:
        response = g4f.ChatCompletion.create(
            model=g4f.models.default,
            messages=[{"role": "user", "content": full_prompt}],
        )
        bot.reply_to(message, response)
    except Exception as e:
        bot.reply_to(message, "❌ Ошибка сети. Попробуй еще раз через 10 секунд!")

print("🚀 Бот запущен!")
bot.polling(none_stop=True)
