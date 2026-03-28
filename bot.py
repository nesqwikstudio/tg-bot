import telebot
from telebot import types
import json
import os
import time
import threading
import random
import string
from datetime import datetime, timedelta

# Конфигурация с твоим токеном
TOKEN = '8246685561:AAGFDSxsKhkvRzTFi1yiyZUZqBRrIc0hsdc'
ADMIN_ID = 7857446636
bot = telebot.TeleBot(TOKEN)

# Файлы для хранения данных
USERS_FILE = 'users.txt'
PROMOS_FILE = 'promos.txt'
TASKS_FILE = 'tasks.txt'
TRADES_FILE = 'trades.txt'
GAMES_FILE = 'games.txt'

# Редкости NFT
RARITY = {
    "common": {"name": "🟢 Обычный", "color": "🟢", "multiplier": 1},
    "uncommon": {"name": "🔵 Необычный", "color": "🔵", "multiplier": 1.5},
    "rare": {"name": "🟣 Редкий", "color": "🟣", "multiplier": 2},
    "epic": {"name": "🟠 Эпический", "color": "🟠", "multiplier": 3},
    "legendary": {"name": "🔴 Легендарный", "color": "🔴", "multiplier": 5}
}

# Каталог NFT (обновлен с новыми)
NFT_LIST = [
    # Существующие
    {"name": "PlushPepe-1191", "url": "t.me/nft/PlushPepe-1191", "price": 100000000, "rarity": "legendary", "emoji": "🐸", "bonus": 100},
    {"name": "HeartLocket-307", "url": "t.me/nft/HeartLocket-307", "price": 500000, "rarity": "epic", "emoji": "❤️", "bonus": 50},
    {"name": "SnoopDogg-470580", "url": "t.me/nft/SnoopDogg-470580", "price": 100000, "rarity": "rare", "emoji": "🐶", "bonus": 25},
    {"name": "SnoopCigar-82500", "url": "t.me/nft/SnoopCigar-82500", "price": 10000, "rarity": "uncommon", "emoji": "🚬", "bonus": 10},
    {"name": "LunarSnake-126342", "url": "t.me/nft/LunarSnake-126342", "price": 5000, "rarity": "common", "emoji": "🐍", "bonus": 5},
    
    # Ранее добавленные
    {"name": "IceCream-135609", "url": "t.me/nft/IceCream-135609", "price": 10000, "rarity": "common", "emoji": "🍦", "bonus": 8},
    {"name": "IceCream-161913", "url": "t.me/nft/IceCream-161913", "price": 20000, "rarity": "uncommon", "emoji": "🍨", "bonus": 15},
    {"name": "LolPop-202702", "url": "t.me/nft/LolPop-202702", "price": 30000, "rarity": "rare", "emoji": "🍭", "bonus": 22},
    {"name": "VoodooDoll-16314", "url": "t.me/nft/VoodooDoll-16314", "price": 50000, "rarity": "rare", "emoji": "🧸", "bonus": 30},
    {"name": "InputKey-7704", "url": "t.me/nft/InputKey-7704", "price": 100000, "rarity": "epic", "emoji": "🔑", "bonus": 45},
    {"name": "LightSword-6184", "url": "t.me/nft/LightSword-6184", "price": 70000, "rarity": "epic", "emoji": "⚔️", "bonus": 40},
    {"name": "CloverPin-106844", "url": "t.me/nft/CloverPin-106844", "price": 60000, "rarity": "rare", "emoji": "🍀", "bonus": 35},
    
    # НОВЫЕ NFT
    {"name": "TopHat-1054", "url": "t.me/nft/TopHat-1054", "price": 75000, "rarity": "rare", "emoji": "🎩", "bonus": 38},
    {"name": "SharpTongue-3745", "url": "t.me/nft/SharpTongue-3745", "price": 45000, "rarity": "uncommon", "emoji": "👅", "bonus": 20},
    {"name": "HeartLocket-360", "url": "t.me/nft/HeartLocket-360", "price": 550000, "rarity": "epic", "emoji": "💖", "bonus": 55},
    {"name": "FreshSocks-56054", "url": "t.me/nft/FreshSocks-56054", "price": 15000, "rarity": "common", "emoji": "🧦", "bonus": 12},
    {"name": "MoonPendant-58305", "url": "t.me/nft/MoonPendant-58305", "price": 85000, "rarity": "rare", "emoji": "🌙", "bonus": 40}
]

# Загрузка данных
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

def load_promos():
    if os.path.exists(PROMOS_FILE):
        with open(PROMOS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_promos(promos):
    with open(PROMOS_FILE, 'w', encoding='utf-8') as f:
        json.dump(promos, f, ensure_ascii=False, indent=4)

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return [{"channel": "@NesqwikStudio", "reward": 5000}]

def save_tasks(tasks):
    with open(TASKS_FILE, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, ensure_ascii=False, indent=4)

def load_trades():
    if os.path.exists(TRADES_FILE):
        with open(TRADES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_trades(trades):
    with open(TRADES_FILE, 'w', encoding='utf-8') as f:
        json.dump(trades, f, ensure_ascii=False, indent=4)

def load_games():
    if os.path.exists(GAMES_FILE):
        with open(GAMES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_games(games):
    with open(GAMES_FILE, 'w', encoding='utf-8') as f:
        json.dump(games, f, ensure_ascii=False, indent=4)

# Инициализация
users = load_users()
promos = load_promos()
tasks = load_tasks()
trades = load_trades()
games = load_games()

# Проверка на администратора
def is_admin(user_id):
    return str(user_id) == str(ADMIN_ID)

# Генерация капчи
def generate_captcha():
    num1 = random.randint(1, 20)
    num2 = random.randint(1, 20)
    operator = random.choice(['+', '-', '*'])
    
    if operator == '+':
        answer = num1 + num2
    elif operator == '-':
        if num1 < num2:
            num1, num2 = num2, num1
        answer = num1 - num2
    else:
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
        answer = num1 * num2
    
    captcha_text = f"{num1} {operator} {num2} = ?"
    return captcha_text, str(answer)

# Автокликер
def auto_clicker_loop():
    while True:
        time.sleep(1)
        for user_id, data in users.items():
            if data.get('autoclicker', 0) > 0:
                data['balance'] += data['autoclicker']
        save_users(users)

threading.Thread(target=auto_clicker_loop, daemon=True).start()

# Клавиатура меню
def main_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(
        types.KeyboardButton("🖱️ КЛИК"),
        types.KeyboardButton("📈 УЛУЧШЕНИЯ"),
        types.KeyboardButton("🖼️ NFT РЫНОК"),
        types.KeyboardButton("🔄 ПЕРЕДАЧА NFT"),
        types.KeyboardButton("🎮 ИГРЫ"),
        types.KeyboardButton("👤 ПРОФИЛЬ"),
        types.KeyboardButton("🏆 ТОП РЕЙТИНГА"),
        types.KeyboardButton("🎁 ПРОМОКОДЫ"),
        types.KeyboardButton("📋 ЗАДАНИЯ")
    )
    return markup

# Проверка подписки
def check_subscription(user_id, channel):
    try:
        status = bot.get_chat_member(channel, user_id).status
        return status in ['member', 'administrator', 'creator']
    except:
        return False

# Команда старт
@bot.message_handler(commands=['start'])
def start(message):
    user_id = str(message.from_user.id)
    
    if user_id not in users:
        users[user_id] = {
            'username': message.from_user.username or message.from_user.first_name,
            'balance': 0,
            'click_power': 1,
            'autoclicker': 0,
            'nft': [],
            'level': 1,
            'completed_tasks': [],
            'used_promos': [],
            'click_count': 0,
            'captcha_required': False,
            'games': {}  # Для хранения временных данных игр
        }
        save_users(users)
    
    if is_admin(user_id):
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        markup.add(
            types.KeyboardButton("🖱️ КЛИК"),
            types.KeyboardButton("📈 УЛУЧШЕНИЯ"),
            types.KeyboardButton("🖼️ NFT РЫНОК"),
            types.KeyboardButton("🔄 ПЕРЕДАЧА NFT"),
            types.KeyboardButton("🎮 ИГРЫ"),
            types.KeyboardButton("👤 ПРОФИЛЬ"),
            types.KeyboardButton("🏆 ТОП РЕЙТИНГА"),
            types.KeyboardButton("🎁 ПРОМОКОДЫ"),
            types.KeyboardButton("📋 ЗАДАНИЯ"),
            types.KeyboardButton("👑 АДМИН ПАНЕЛЬ")
        )
        bot.send_message(
            message.chat.id,
            f"👋 Добро пожаловать, Администратор {message.from_user.first_name}!\n\n"
            f"💰 Твой баланс: {users[user_id]['balance']} NC\n"
            f"🖱️ Сила клика: {users[user_id]['click_power']}\n"
            f"⚡ Автокликер: {users[user_id]['autoclicker']} NC/сек",
            reply_markup=markup
        )
    else:
        bot.send_message(
            message.chat.id,
            f"👋 Добро пожаловать, {message.from_user.first_name}!\n\n"
            f"💰 Твой баланс: {users[user_id]['balance']} NC\n"
            f"🖱️ Сила клика: {users[user_id]['click_power']}\n"
            f"⚡ Автокликер: {users[user_id]['autoclicker']} NC/сек",
            reply_markup=main_keyboard()
        )

# АДМИН ПАНЕЛЬ
@bot.message_handler(func=lambda message: message.text == "👑 АДМИН ПАНЕЛЬ")
def admin_panel(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "❌ У вас нет прав администратора!")
        return
        
    text = (
        "👑 АДМИНИСТРАТОРСКАЯ ПАНЕЛЬ\n\n"
        "📊 Статистика:\n"
        f"👥 Пользователей: {len(users)}\n"
        f"🎁 Промокодов: {len(promos)}\n"
        f"📋 Заданий: {len(tasks)}\n"
        f"🖼️ NFT в каталоге: {len(NFT_LIST)}\n"
        f"🔄 Активных обменов: {len(trades)}\n\n"
        "🔧 Доступные команды:\n"
        "/createpromo НАЗВАНИЕ СУММА КОЛ-ВО\n"
        "/dellpromo НАЗВАНИЕ\n"
        "/dellacc @юзернейм\n"
        "/setstats @канал СУММА\n"
        "/dellstats @канал\n"
        "/givenft НАЗВАНИЕ_NFT @юзернейм\n"
        "/listpromo\n"
        "/listusers"
    )
    bot.send_message(message.chat.id, text)

# ================== КЛИК С КАПЧЕЙ ==================

@bot.message_handler(func=lambda message: message.text == "🖱️ КЛИК")
def click(message):
    user_id = str(message.from_user.id)
    
    if users[user_id].get('captcha_required', False):
        bot.send_message(
            message.chat.id,
            "❌ Сначала пройдите капчу! Нажмите /captcha"
        )
        return
    
    users[user_id]['click_count'] = users[user_id].get('click_count', 0) + 1
    users[user_id]['balance'] += users[user_id]['click_power']
    
    if users[user_id]['click_count'] >= 100:
        users[user_id]['captcha_required'] = True
        users[user_id]['click_count'] = 0
        
        captcha_text, answer = generate_captcha()
        users[user_id]['captcha_answer'] = answer
        
        bot.send_message(
            message.chat.id,
            f"⚠️ ВНИМАНИЕ! КАПЧА!\n\nРешите пример: {captcha_text}\n\nНапишите ответ цифрой."
        )
    
    save_users(users)
    
    bot.send_message(
        message.chat.id,
        f"🖱️ +{users[user_id]['click_power']} NC!\n\n"
        f"💰 Баланс: {users[user_id]['balance']} NC\n"
        f"📊 Кликов до следующей капчи: {100 - users[user_id]['click_count']}"
    )

# Обработка капчи
@bot.message_handler(func=lambda message: users.get(str(message.from_user.id), {}).get('captcha_required', False))
def handle_captcha(message):
    user_id = str(message.from_user.id)
    
    if message.text == users[user_id]['captcha_answer']:
        users[user_id]['captcha_required'] = False
        users[user_id]['captcha_answer'] = None
        save_users(users)
        bot.send_message(
            message.chat.id,
            "✅ Капча пройдена! Можете продолжать кликать."
        )
    else:
        bot.send_message(
            message.chat.id,
            f"❌ Неправильный ответ! Попробуйте еще раз."
        )

# Команда для ручного запуска капчи
@bot.message_handler(commands=['captcha'])
def captcha_command(message):
    user_id = str(message.from_user.id)
    
    if not users[user_id].get('captcha_required', False):
        users[user_id]['captcha_required'] = True
    
    captcha_text, answer = generate_captcha()
    users[user_id]['captcha_answer'] = answer
    
    bot.send_message(
        message.chat.id,
        f"🧮 КАПЧА\n\nРешите пример: {captcha_text}\n\nНапишите ответ цифрой."
    )
    save_users(users)

# ================== УЛУЧШЕНИЯ ==================

@bot.message_handler(func=lambda message: message.text == "📈 УЛУЧШЕНИЯ")
def upgrades(message):
    user_id = str(message.from_user.id)
    
    # Считаем стоимость следующего улучшения
    next_autoclicker_price = 100 + (users[user_id]['autoclicker'] * 50)  # +50 NC за каждый купленный автокликер
    next_click_price = 50 + ((users[user_id]['click_power'] - 1) // 2 * 25)  # +25 NC за каждые 2 уровня
    
    text = (
        f"📈 **МАГАЗИН УЛУЧШЕНИЙ**\n\n"
        f"🤖 **АВТОКЛИКЕР**\n"
        f"   Текущий уровень: {users[user_id]['autoclicker']}\n"
        f"   Дает: +1 NC/сек\n"
        f"   Следующий уровень: {next_autoclicker_price} NC\n\n"
        f"🖱️ **УЛУЧШЕНИЕ КЛИКА**\n"
        f"   Текущая сила: {users[user_id]['click_power']} NC/клик\n"
        f"   Дает: +2 NC/клик\n"
        f"   Следующий уровень: {next_click_price} NC\n\n"
        f"💰 Ваш баланс: {users[user_id]['balance']} NC"
    )
    
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton(f"🤖 АВТОКЛИКЕР | {next_autoclicker_price} NC", callback_data="buy_autoclicker"),
        types.InlineKeyboardButton(f"🖱️ УЛУЧШИТЬ КЛИК | {next_click_price} NC", callback_data="upgrade_click"),
        types.InlineKeyboardButton("📊 СТАТИСТИКА УЛУЧШЕНИЙ", callback_data="upgrade_stats")
    )
    
    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: call.data == "buy_autoclicker")
def buy_autoclicker(call):
    user_id = str(call.from_user.id)
    
    # Рассчитываем стоимость
    price = 100 + (users[user_id]['autoclicker'] * 50)
    
    if users[user_id]['balance'] >= price:
        users[user_id]['balance'] -= price
        users[user_id]['autoclicker'] += 1
        save_users(users)
        
        text = (
            f"✅ **АВТОКЛИКЕР УЛУЧШЕН!**\n\n"
            f"🤖 Новый уровень: {users[user_id]['autoclicker']}\n"
            f"⚡ Теперь дает: +{users[user_id]['autoclicker']} NC/сек\n"
            f"💰 Потрачено: {price} NC\n"
            f"💳 Остаток: {users[user_id]['balance']} NC"
        )
        
        bot.answer_callback_query(call.id, f"✅ Автокликер улучшен! +{users[user_id]['autoclicker']} NC/сек")
        bot.edit_message_text(
            text,
            call.message.chat.id,
            call.message.message_id,
            parse_mode="Markdown"
        )
        
        # Показываем обновленное меню через 3 секунды
        time.sleep(3)
        upgrades(call.message)
        
    else:
        bot.answer_callback_query(call.id, f"❌ Недостаточно NC! Нужно {price} NC")

@bot.callback_query_handler(func=lambda call: call.data == "upgrade_click")
def upgrade_click(call):
    user_id = str(call.from_user.id)
    
    # Рассчитываем стоимость (50 + 25 за каждые 2 улучшения)
    price = 50 + ((users[user_id]['click_power'] - 1) // 2 * 25)
    
    if users[user_id]['balance'] >= price:
        users[user_id]['balance'] -= price
        users[user_id]['click_power'] += 2
        save_users(users)
        
        text = (
            f"✅ **УЛУЧШЕНИЕ КЛИКА!**\n\n"
            f"🖱️ Новая сила клика: {users[user_id]['click_power']} NC/клик\n"
            f"💰 Потрачено: {price} NC\n"
            f"💳 Остаток: {users[user_id]['balance']} NC"
        )
        
        bot.answer_callback_query(call.id, f"✅ Клик улучшен! +{users[user_id]['click_power']} NC/клик")
        bot.edit_message_text(
            text,
            call.message.chat.id,
            call.message.message_id,
            parse_mode="Markdown"
        )
        
        # Показываем обновленное меню через 3 секунды
        time.sleep(3)
        upgrades(call.message)
        
    else:
        bot.answer_callback_query(call.id, f"❌ Недостаточно NC! Нужно {price} NC")

@bot.callback_query_handler(func=lambda call: call.data == "upgrade_stats")
def upgrade_stats(call):
    user_id = str(call.from_user.id)
    
    # Рассчитываем общую стоимость всех улучшений
    total_autoclicker_cost = 0
    for i in range(users[user_id]['autoclicker']):
        total_autoclicker_cost += 100 + (i * 50)
    
    total_click_cost = 0
    click_levels = (users[user_id]['click_power'] - 1) // 2
    for i in range(click_levels):
        total_click_cost += 50 + (i * 25)
    
    # Рассчитываем прибыль в минуту/час
    profit_per_minute = users[user_id]['autoclicker'] * 60
    profit_per_hour = profit_per_minute * 60
    
    text = (
        f"📊 **СТАТИСТИКА УЛУЧШЕНИЙ**\n\n"
        f"🤖 **АВТОКЛИКЕР**\n"
        f"   Уровень: {users[user_id]['autoclicker']}\n"
        f"   Всего потрачено: {total_autoclicker_cost} NC\n"
        f"   Прибыль в минуту: {profit_per_minute} NC\n"
        f"   Прибыль в час: {profit_per_hour} NC\n\n"
        f"🖱️ **УЛУЧШЕНИЕ КЛИКА**\n"
        f"   Сила клика: {users[user_id]['click_power']} NC\n"
        f"   Всего потрачено: {total_click_cost} NC\n"
        f"   Всего улучшений: {click_levels}\n\n"
        f"💰 **ОКУПАЕМОСТЬ**\n"
        f"   Автокликер окупится за: {total_autoclicker_cost // profit_per_hour if profit_per_hour > 0 else '∞'} часов"
    )
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_upgrades"))
    
    bot.edit_message_text(
        text,
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

@bot.callback_query_handler(func=lambda call: call.data == "back_to_upgrades")
def back_to_upgrades(call):
    upgrades(call.message)

# ================== NFT РЫНОК (ПОЛНОСТЬЮ) ==================

@bot.message_handler(func=lambda message: message.text == "🖼️ NFT РЫНОК")
def nft_market(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🏪 ВСЕ NFT", callback_data="nft_all"),
        types.InlineKeyboardButton("💰 ПО ЦЕНЕ", callback_data="nft_by_price"),
        types.InlineKeyboardButton("💎 ПО РЕДКОСТИ", callback_data="nft_by_rarity"),
        types.InlineKeyboardButton("🏆 ТОП NFT", callback_data="nft_top"),
        types.InlineKeyboardButton("📊 МОИ NFT", callback_data="nft_my"),
        types.InlineKeyboardButton("🎁 СЛУЧАЙНЫЙ NFT", callback_data="nft_random")
    )
    
    # Подсчет NFT по редкостям
    rarity_count = {}
    for nft in NFT_LIST:
        rarity_count[nft['rarity']] = rarity_count.get(nft['rarity'], 0) + 1
    
    text = (
        "╔════════════════════════╗\n"
        "║    🖼️ NFT МАРКЕТПЛЕЙС   ║\n"
        "╠════════════════════════╣\n"
        f"║ 📊 Всего NFT: {len(NFT_LIST)}       ║\n"
        f"║ 🔴 Легендарных: {rarity_count.get('legendary', 0)}      ║\n"
        f"║ 🟠 Эпических: {rarity_count.get('epic', 0)}        ║\n"
        f"║ 🟣 Редких: {rarity_count.get('rare', 0)}           ║\n"
        f"║ 🔵 Необычных: {rarity_count.get('uncommon', 0)}        ║\n"
        f"║ 🟢 Обычных: {rarity_count.get('common', 0)}          ║\n"
        "╚════════════════════════╝"
    )
    
    bot.send_message(message.chat.id, text, reply_markup=markup)

# ВСЕ NFT
@bot.callback_query_handler(func=lambda call: call.data == "nft_all")
def nft_all(call):
    markup = types.InlineKeyboardMarkup(row_width=1)
    
    # Группируем по редкости
    for rarity_name, rarity_data in RARITY.items():
        nfts = [n for n in NFT_LIST if n['rarity'] == rarity_name]
        if nfts:
            for nft in nfts:
                markup.add(types.InlineKeyboardButton(
                    f"{rarity_data['color']} {nft['emoji']} {nft['name']} - {nft['price']} NC",
                    callback_data=f"buy_{nft['name']}"
                ))
    
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_nft_market"))
    
    bot.edit_message_text(
        "🏪 **ВСЕ NFT**\n\nВыберите NFT для покупки:",
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

# ПО ЦЕНЕ
@bot.callback_query_handler(func=lambda call: call.data == "nft_by_price")
def nft_by_price(call):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("⬆️ ПО ВОЗРАСТАНИЮ", callback_data="nft_price_low"),
        types.InlineKeyboardButton("⬇️ ПО УБЫВАНИЮ", callback_data="nft_price_high"),
        types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_nft_market")
    )
    
    bot.edit_message_text(
        "💰 **СОРТИРОВКА ПО ЦЕНЕ**\n\nВыберите направление:",
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

@bot.callback_query_handler(func=lambda call: call.data == "nft_price_low")
def nft_price_low(call):
    sorted_nfts = sorted(NFT_LIST, key=lambda x: x['price'])
    show_nft_list(call, sorted_nfts, "💰 NFT ПО ВОЗРАСТАНИЮ ЦЕНЫ")

@bot.callback_query_handler(func=lambda call: call.data == "nft_price_high")
def nft_price_high(call):
    sorted_nfts = sorted(NFT_LIST, key=lambda x: x['price'], reverse=True)
    show_nft_list(call, sorted_nfts, "💰 NFT ПО УБЫВАНИЮ ЦЕНЫ")

# ПО РЕДКОСТИ
@bot.callback_query_handler(func=lambda call: call.data == "nft_by_rarity")
def nft_by_rarity(call):
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("🔴 ЛЕГЕНДАРНЫЕ", callback_data="rarity_legendary"),
        types.InlineKeyboardButton("🟠 ЭПИЧЕСКИЕ", callback_data="rarity_epic"),
        types.InlineKeyboardButton("🟣 РЕДКИЕ", callback_data="rarity_rare"),
        types.InlineKeyboardButton("🔵 НЕОБЫЧНЫЕ", callback_data="rarity_uncommon"),
        types.InlineKeyboardButton("🟢 ОБЫЧНЫЕ", callback_data="rarity_common"),
        types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_nft_market")
    )
    
    bot.edit_message_text(
        "💎 **ФИЛЬТР ПО РЕДКОСТИ**\n\nВыберите редкость:",
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("rarity_"))
def show_by_rarity(call):
    rarity = call.data.replace("rarity_", "")
    filtered_nfts = [n for n in NFT_LIST if n['rarity'] == rarity]
    rarity_name = RARITY[rarity]['name']
    show_nft_list(call, filtered_nfts, f"💎 {rarity_name} NFT")

# ТОП NFT
@bot.callback_query_handler(func=lambda call: call.data == "nft_top")
def nft_top(call):
    top_nfts = sorted(NFT_LIST, key=lambda x: x['price'], reverse=True)[:5]
    
    text = "🏆 **ТОП 5 САМЫХ ДОРОГИХ NFT**\n\n"
    for i, nft in enumerate(top_nfts, 1):
        text += f"{i}. {nft['emoji']} {nft['name']}\n"
        text += f"   💰 Цена: {nft['price']} NC\n"
        text += f"   ⚡ Бонус: +{nft['bonus']} NC/клик\n\n"
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_nft_market"))
    
    bot.edit_message_text(
        text,
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

# МОИ NFT
@bot.callback_query_handler(func=lambda call: call.data == "nft_my")
def nft_my(call):
    user_id = str(call.from_user.id)
    
    if not users[user_id]['nft']:
        text = "📊 **ВАШИ NFT**\n\nУ вас пока нет NFT. Купите их в маркетплейсе!"
    else:
        text = "📊 **ВАШИ NFT**\n\n"
        total_bonus = 0
        
        for nft_url in users[user_id]['nft']:
            nft = next((n for n in NFT_LIST if n['url'] == nft_url), None)
            if nft:
                text += f"{nft['emoji']} {nft['name']}\n"
                text += f"   💰 Стоимость: {nft['price']} NC\n"
                text += f"   ⚡ Бонус: +{nft['bonus']} NC/клик\n\n"
                total_bonus += nft['bonus']
        
        text += f"📊 Общий бонус: +{total_bonus} NC/клик"
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_nft_market"))
    
    bot.edit_message_text(
        text,
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

# СЛУЧАЙНЫЙ NFT
@bot.callback_query_handler(func=lambda call: call.data == "nft_random")
def nft_random(call):
    random_nft = random.choice(NFT_LIST)
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton(f"💰 Купить за {random_nft['price']} NC", callback_data=f"buy_{random_nft['name']}"),
        types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_nft_market")
    )
    
    rarity_name = RARITY[random_nft['rarity']]['name']
    text = (
        f"🎲 **СЛУЧАЙНЫЙ NFT**\n\n"
        f"{random_nft['emoji']} **{random_nft['name']}**\n"
        f"⭐ Редкость: {rarity_name}\n"
        f"💰 Цена: {random_nft['price']} NC\n"
        f"⚡ Бонус: +{random_nft['bonus']} NC/клик\n\n"
        f"Хотите купить?"
    )
    
    bot.edit_message_text(
        text,
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

# Вспомогательная функция для показа списка NFT
def show_nft_list(call, nfts, title):
    markup = types.InlineKeyboardMarkup(row_width=1)
    
    for nft in nfts:
        markup.add(types.InlineKeyboardButton(
            f"{RARITY[nft['rarity']]['color']} {nft['emoji']} {nft['name']} - {nft['price']} NC",
            callback_data=f"buy_{nft['name']}"
        ))
    
    markup.add(types.InlineKeyboardButton("🔙 Назад", callback_data="back_to_nft_market"))
    
    bot.edit_message_text(
        f"{title}\n\nВыберите NFT для покупки:",
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )

# ПОКУПКА NFT
@bot.callback_query_handler(func=lambda call: call.data.startswith("buy_"))
def buy_nft(call):
    user_id = str(call.from_user.id)
    nft_name = call.data.replace("buy_", "")
    nft = next((n for n in NFT_LIST if n['name'] == nft_name), None)
    
    if not nft:
        bot.answer_callback_query(call.id, "❌ NFT не найден!")
        return
    
    if nft['url'] in users[user_id]['nft']:
        bot.answer_callback_query(call.id, "❌ У вас уже есть этот NFT!")
        return
    
    if users[user_id]['balance'] < nft['price']:
        bot.answer_callback_query(call.id, f"❌ Недостаточно NC! Нужно {nft['price']} NC")
        return
    
    # Покупка
    users[user_id]['balance'] -= nft['price']
    users[user_id]['nft'].append(nft['url'])
    users[user_id]['click_power'] += nft['bonus']
    users[user_id]['level'] = len(users[user_id]['nft']) + 1
    save_users(users)
    
    text = (
        f"✅ **ПОКУПКА УСПЕШНА!**\n\n"
        f"{nft['emoji']} {nft['name']}\n"
        f"💰 Стоимость: {nft['price']} NC\n"
        f"⚡ Бонус: +{nft['bonus']} NC/клик\n\n"
        f"💳 Остаток: {users[user_id]['balance']} NC"
    )
    
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🔙 В рынок", callback_data="back_to_nft_market"))
    
    bot.edit_message_text(
        text,
        call.message.chat.id,
        call.message.message_id,
        reply_markup=markup,
        parse_mode="Markdown"
    )
    
    bot.answer_callback_query(call.id, f"✅ Вы купили {nft_name}!")

# Назад в рынок NFT
@bot.callback_query_handler(func=lambda call: call.data == "back_to_nft_market")
def back_to_nft_market(call):
    nft_market(call.message)

# ================== ПЕРЕДАЧА NFT ==================

@bot.message_handler(func=lambda message: message.text == "🔄 ПЕРЕДАЧА NFT")
def transfer_nft_menu(message):
    user_id = str(message.from_user.id)
    
    if not users[user_id]['nft']:
        bot.send_message(message.chat.id, "❌ У вас нет NFT для передачи!")
        return
    
    msg = bot.send_message(message.chat.id, "Введите @юзернейм получателя и название NFT через пробел:\n\nПример: @friend SnoopDogg-470580")
    bot.register_next_step_handler(msg, process_transfer)

def process_transfer(message):
    try:
        user_id = str(message.from_user.id)
        parts = message.text.split()
        
        if len(parts) < 2:
            bot.send_message(message.chat.id, "❌ Неверный формат! Используйте: @юзернейм НАЗВАНИЕ_NFT")
            return
        
        username = parts[0].replace('@', '')
        nft_name = ' '.join(parts[1:])
        
        # Находим NFT
        nft = next((n for n in NFT_LIST if n['name'].lower() == nft_name.lower()), None)
        
        if not nft:
            bot.send_message(message.chat.id, f"❌ NFT {nft_name} не найден в каталоге!")
            return
        
        # Проверяем наличие NFT у отправителя
        if nft['url'] not in users[user_id]['nft']:
            bot.send_message(message.chat.id, f"❌ У вас нет NFT {nft['name']}!")
            return
        
        # Находим получателя
        receiver_id = None
        for uid, data in users.items():
            if data['username'].lower() == username.lower():
                receiver_id = uid
                break
        
        if not receiver_id:
            bot.send_message(message.chat.id, f"❌ Пользователь @{username} не найден!")
            return
        
        # Передаем NFT
        users[user_id]['nft'].remove(nft['url'])
        users[user_id]['click_power'] -= nft['bonus']
        
        users[receiver_id]['nft'].append(nft['url'])
        users[receiver_id]['click_power'] += nft['bonus']
        users[receiver_id]['level'] = len(users[receiver_id]['nft']) + 1
        
        save_users(users)
        
        bot.send_message(message.chat.id, f"✅ Вы передали {nft['emoji']} {nft['name']} @{username}!")
        
        try:
            bot.send_message(receiver_id, f"🎁 Вам передали {nft['emoji']} {nft['name']} от @{users[user_id]['username']}!\n⚡ +{nft['bonus']} NC/клик")
        except:
            pass
            
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Ошибка: {e}")

# ================== ИГРЫ ==================

@bot.message_handler(func=lambda message: message.text == "🎮 ИГРЫ")
def games_menu(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("🎰 АВТОМАТ", callback_data="game_slot"),
        types.InlineKeyboardButton("🚀 РАКЕТКА (КРАШ)", callback_data="game_crash"),
        types.InlineKeyboardButton("🏀 БАСКЕТБОЛ", callback_data="game_basketball"),
        types.InlineKeyboardButton("📊 МОЯ СТАТИСТИКА", callback_data="game_stats")
    )
    
    text = (
        "🎮 **ИГРОВОЙ ЦЕНТР**\n\n"
        "🎰 **АВТОМАТ** - играй на NC или NFT, лови комбинации\n"
        "🚀 **РАКЕТКА (КРАШ)** - ставь и забирай до взлета\n"
        "🏀 **БАСКЕТБОЛ** - стикер-игра на точность\n\n"
        "Выбери игру:"
    )
    
    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="Markdown")

# [Здесь должны быть все функции игр - game_slot, game_crash, game_basketball, game_stats]
# Они остаются без изменений из вашего кода

# ================== ПРОФИЛЬ ==================

@bot.message_handler(func=lambda message: message.text == "👤 ПРОФИЛЬ")
def profile(message):
    user_id = str(message.from_user.id)
    user = users[user_id]
    
    nft_bonus = 0
    nft_list = []
    for nft_url in user['nft']:
        nft = next((n for n in NFT_LIST if n['url'] == nft_url), None)
        if nft:
            nft_bonus += nft['bonus']
            nft_list.append(f"  {nft['emoji']} {nft['name']} (+{nft['bonus']})")
    
    nft_text = "\n".join(nft_list) if nft_list else "  Нет NFT"
    
    text = (
        f"╔════════════════════════╗\n"
        f"║    👤 ПРОФИЛЬ          ║\n"
        f"╠════════════════════════╣\n"
        f"║ 🆔 @{user['username']}\n"
        f"║ 💰 Баланс: {user['balance']} NC\n"
        f"║ 📊 Уровень: {user['level']}\n"
        f"║ 🖱️ Сила клика: {user['click_power']} NC\n"
        f"║ ⚡ Автокликер: {user['autoclicker']} NC/сек\n"
        f"║ 🎁 Бонус от NFT: +{nft_bonus} NC/клик\n"
        f"║ 📊 Кликов до капчи: {100 - user.get('click_count', 0)}\n"
        f"╠════════════════════════╣\n"
        f"║ 🖼️ NFT В КОЛЛЕКЦИИ:\n"
        f"{nft_text}\n"
        f"╚════════════════════════╝"
    )
    bot.send_message(message.chat.id, text)

# ================== ТОП РЕЙТИНГА ==================

@bot.message_handler(func=lambda message: message.text == "🏆 ТОП РЕЙТИНГА")
def top_rating(message):
    sorted_users = sorted(users.items(), key=lambda x: x[1]['balance'], reverse=True)[:10]
    
    text = "🏆 ТОП 10 ИГРОКОВ\n\n"
    for i, (user_id, data) in enumerate(sorted_users, 1):
        nft_count = len(data['nft'])
        medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
        text += f"{medal} @{data['username']}\n"
        text += f"   💰 {data['balance']} NC | 🖼️ {nft_count} NFT | 📊 {data['level']} lvl\n\n"
    
    bot.send_message(message.chat.id, text)

# ================== ПРОМОКОДЫ ==================

@bot.message_handler(func=lambda message: message.text == "🎁 ПРОМОКОДЫ")
def promos_menu(message):
    msg = bot.send_message(message.chat.id, "Введите промокод:")
    bot.register_next_step_handler(msg, process_promo)

def process_promo(message):
    user_id = str(message.from_user.id)
    promo_code = message.text.strip().upper()
    
    if promo_code in promos:
        promo = promos[promo_code]
        
        if promo['uses'] >= promo['max_uses']:
            bot.send_message(message.chat.id, "❌ Промокод больше недействителен!")
            return
        
        if promo_code in users[user_id]['used_promos']:
            bot.send_message(message.chat.id, "❌ Вы уже использовали этот промокод!")
            return
        
        users[user_id]['balance'] += promo['amount']
        users[user_id]['used_promos'].append(promo_code)
        promo['uses'] += 1
        save_users(users)
        save_promos(promos)
        
        bot.send_message(message.chat.id, f"✅ Промокод активирован! +{promo['amount']} NC")
    else:
        bot.send_message(message.chat.id, "❌ Недействительный промокод!")

# ================== ЗАДАНИЯ ==================

@bot.message_handler(func=lambda message: message.text == "📋 ЗАДАНИЯ")
def tasks_menu(message):
    user_id = str(message.from_user.id)
    text = "📋 Доступные задания:\n\n"
    markup = types.InlineKeyboardMarkup(row_width=2)
    
    for task in tasks:
        if task['channel'] not in users[user_id]['completed_tasks']:
            text += f"📌 Подписаться на {task['channel']}\n💰 Награда: {task['reward']} NC\n\n"
            markup.add(
                types.InlineKeyboardButton("📱 Перейти", url=f"https://t.me/{task['channel'][1:]}"),
                types.InlineKeyboardButton("✅ Проверить", callback_data=f"check_task_{task['channel']}")
            )
    
    if not markup.keyboard:
        text = "✅ Все задания выполнены!"
        bot.send_message(message.chat.id, text)
    else:
        bot.send_message(message.chat.id, text, reply_markup=markup)

# ПРОВЕРКА ЗАДАНИЙ
@bot.callback_query_handler(func=lambda call: call.data.startswith("check_task_"))
def check_task(call):
    user_id = str(call.from_user.id)
    channel = call.data.replace("check_task_", "")
    task = next((t for t in tasks if t['channel'] == channel), None)
    
    if task:
        if check_subscription(call.from_user.id, channel):
            if channel not in users[user_id]['completed_tasks']:
                users[user_id]['balance'] += task['reward']
                users[user_id]['completed_tasks'].append(channel)
                save_users(users)
                bot.answer_callback_query(call.id, f"✅ +{task['reward']} NC получены!")
                bot.send_message(
                    call.message.chat.id,
                    f"✅ Задание выполнено!\n💰 +{task['reward']} NC"
                )
            else:
                bot.answer_callback_query(call.id, "❌ Задание уже выполнено!")
        else:
            bot.answer_callback_query(call.id, "❌ Вы не подписаны на канал!")

# ================== АДМИН КОМАНДЫ ==================

@bot.message_handler(commands=['createpromo'])
def create_promo(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "❌ У вас нет прав администратора!")
        return
    
    try:
        args = message.text.split()
        if len(args) != 4:
            bot.reply_to(message, "❌ Использование: /createpromo НАЗВАНИЕ СУММА КОЛ-ВО")
            return
        
        promo_code = args[1].upper()
        amount = int(args[2])
        max_uses = int(args[3])
        
        promos[promo_code] = {
            'amount': amount,
            'max_uses': max_uses,
            'uses': 0
        }
        save_promos(promos)
        
        bot.reply_to(
            message, 
            f"✅ Промокод создан!\n\n📋 {promo_code}\n💰 {amount} NC\n📊 {max_uses} активаций"
        )
    except:
        bot.reply_to(message, "❌ Ошибка! Проверьте формат команды.")

@bot.message_handler(commands=['listpromo'])
def list_promos(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "❌ У вас нет прав администратора!")
        return
    
    if not promos:
        bot.reply_to(message, "📋 Нет промокодов!")
        return
    
    text = "📋 ПРОМОКОДЫ:\n\n"
    for code, data in promos.items():
        text += f"🔹 {code}\n   💰 {data['amount']} NC\n   📊 {data['uses']}/{data['max_uses']}\n\n"
    
    bot.reply_to(message, text)

@bot.message_handler(commands=['dellpromo'])
def delete_promo(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "❌ У вас нет прав администратора!")
        return
    
    try:
        promo_code = message.text.split()[1].upper()
        if promo_code in promos:
            del promos[promo_code]
            save_promos(promos)
            bot.reply_to(message, f"✅ Промокод {promo_code} удален!")
        else:
            bot.reply_to(message, "❌ Промокод не найден!")
    except:
        bot.reply_to(message, "❌ Использование: /dellpromo НАЗВАНИЕ")

@bot.message_handler(commands=['dellacc'])
def delete_account(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "❌ У вас нет прав администратора!")
        return
    
    try:
        username = message.text.split()[1].replace('@', '')
        user_id = None
        for uid, data in users.items():
            if data['username'].lower() == username.lower():
                user_id = uid
                break
        
        if user_id:
            del users[user_id]
            save_users(users)
            bot.reply_to(message, f"✅ Аккаунт @{username} удален!")
        else:
            bot.reply_to(message, "❌ Пользователь не найден!")
    except:
        bot.reply_to(message, "❌ Использование: /dellacc @юзернейм")

@bot.message_handler(commands=['setstats'])
def set_task(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "❌ У вас нет прав администратора!")
        return
    
    try:
        args = message.text.split()
        channel = args[1]
        reward = int(args[2])
        
        tasks.append({"channel": channel, "reward": reward})
        save_tasks(tasks)
        
        bot.reply_to(message, f"✅ Задание добавлено!\n📌 {channel}\n💰 {reward} NC")
    except:
        bot.reply_to(message, "❌ Использование: /setstats @канал СУММА")

@bot.message_handler(commands=['dellstats'])
def delete_task(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "❌ У вас нет прав администратора!")
        return
    
    try:
        channel = message.text.split()[1]
        global tasks
        tasks = [t for t in tasks if t['channel'] != channel]
        save_tasks(tasks)
        
        bot.reply_to(message, f"✅ Задание {channel} удалено!")
    except:
        bot.reply_to(message, "❌ Использование: /dellstats @канал")

@bot.message_handler(commands=['givenft'])
def give_nft(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "❌ У вас нет прав администратора!")
        return
    
    try:
        args = message.text.split()
        nft_name = args[1]
        username = args[2].replace('@', '')
        
        nft = next((n for n in NFT_LIST if n['name'].lower() == nft_name.lower()), None)
        
        if not nft:
            bot.reply_to(message, "❌ NFT не найден!")
            return
        
        user_id = None
        for uid, data in users.items():
            if data['username'].lower() == username.lower():
                user_id = uid
                break
        
        if user_id:
            if nft['url'] not in users[user_id]['nft']:
                users[user_id]['nft'].append(nft['url'])
                users[user_id]['click_power'] += nft['bonus']
                users[user_id]['level'] = len(users[user_id]['nft']) + 1
                save_users(users)
                
                try:
                    bot.send_message(
                        user_id,
                        f"🎁 Вам выдан NFT {nft['emoji']} {nft['name']} от администратора!\n⚡ +{nft['bonus']} NC/клик"
                    )
                except:
                    pass
                
                bot.reply_to(message, f"✅ NFT {nft_name} выдан @{username}!")
            else:
                bot.reply_to(message, "❌ У пользователя уже есть этот NFT!")
        else:
            bot.reply_to(message, "❌ Пользователь не найден!")
    except:
        bot.reply_to(message, "❌ Использование: /givenft НАЗВАНИЕ_NFT @юзернейм")

@bot.message_handler(commands=['listusers'])
def list_users(message):
    if not is_admin(message.from_user.id):
        bot.reply_to(message, "❌ У вас нет прав администратора!")
        return
    
    text = "📊 СПИСОК ПОЛЬЗОВАТЕЛЕЙ:\n\n"
    for user_id, data in users.items():
        text += f"🆔 @{data['username']}\n"
        text += f"   💰 {data['balance']} NC | 🖼️ {len(data['nft'])} NFT\n\n"
    
    if len(text) > 4000:
        text = text[:4000] + "...\n\n(слишком много пользователей)"
    
    bot.reply_to(message, text)

# Запуск бота
if __name__ == "__main__":
    print("🚀 Бот запущен...")
    print(f"👑 Админ ID: {ADMIN_ID}")
    print(f"📊 Пользователей: {len(users)}")
    print(f"🖼️ NFT в каталоге: {len(NFT_LIST)}")
    
    rarity_count = {}
    for nft in NFT_LIST:
        rarity_count[nft['rarity']] = rarity_count.get(nft['rarity'], 0) + 1
    
    print("\n📊 Статистика NFT:")
    for rarity, count in rarity_count.items():
        print(f"   {RARITY[rarity]['color']} {RARITY[rarity]['name']}: {count}")
    
    bot.infinity_polling()
#сделал несквик