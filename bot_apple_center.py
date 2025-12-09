
import logging
from telegram import (
    Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardRemove,
    InputMediaPhoto
)
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler,
    ConversationHandler, ContextTypes, filters
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ---------- Налаштування ----------
BOT_TOKEN = "8518691042:AAEvgIzEAq61q2gLEe_TwDVeR86ky0JNYVc"
ADMIN_IDS = [791382167]
ADMIN_USERNAME = "Arch666666"
# ---------- Стани ----------
(
    CHOOSING_MODEL,
    CHOOSING_MEMORY,
    CHOOSING_SIM,
    ENTER_CONDITION,
    PHOTO_UPLOAD,          
    ENTER_BATTERY,
    CHECK_PANIC,
    WAIT_PANIC_APPROVE,
    CHOOSING_COLOR,
    ENTER_COLOR_QTY,
    ENTER_TOTAL_QTY,
    ENTER_IDEAL_PRICE,
) = range(12)

# ---------- Каталог ----------
CATALOG = {
    "iPhone 6": {"memories": ["16", "32", "64", "128"], "colors": ["Space Gray", "Silver", "Gold"]},
    "iPhone 6 Plus": {"memories": ["16", "32", "64", "128"], "colors": ["Space Gray", "Silver", "Gold"]},
    "iPhone 6s": {"memories": ["16", "32", "64", "128"], "colors": ["Space Gray", "Silver", "Gold", "Rose Gold"]},
    "iPhone 6s Plus": {"memories": ["16", "32", "64", "128"], "colors": ["Space Gray", "Silver", "Gold", "Rose Gold"]},
    "iPhone SE (1st gen)": {"memories": ["16", "32", "64", "128"], "colors": ["Space Gray", "Silver", "Gold", "Rose Gold"]},
    "iPhone 7": {"memories": ["32", "128", "256"], "colors": ["Jet Black", "Black", "Silver", "Gold", "Rose Gold", "PRODUCT RED"]},
    "iPhone 7 Plus": {"memories": ["32", "128", "256"], "colors": ["Jet Black", "Black", "Silver", "Gold", "Rose Gold", "PRODUCT RED"]},
    "iPhone 8": {"memories": ["64", "128", "256"], "colors": ["Silver", "Space Gray", "Gold", "PRODUCT RED"]},
    "iPhone 8 Plus": {"memories": ["64", "128", "256"], "colors": ["Silver", "Space Gray", "Gold", "PRODUCT RED"]},
    "iPhone X": {"memories": ["64", "256"], "colors": ["Space Gray", "Silver"]},
    "iPhone XR": {"memories": ["64", "128", "256"], "colors": ["Black", "White", "Blue", "Yellow", "Coral", "PRODUCT RED"]},
    "iPhone XS": {"memories": ["64", "256", "512"], "colors": ["Silver", "Space Gray", "Gold"]},
    "iPhone XS Max": {"memories": ["64", "256", "512"], "colors": ["Silver", "Space Gray", "Gold"]},
    "iPhone 11": {"memories": ["64", "128", "256"], "colors": ["Black", "White", "Green", "Purple", "Yellow", "PRODUCT RED"]},
    "iPhone 11 Pro": {"memories": ["64", "256", "512"], "colors": ["Space Gray", "Silver", "Gold", "Midnight Green"]},
    "iPhone 11 Pro Max": {"memories": ["64", "256", "512"], "colors": ["Space Gray", "Silver", "Gold", "Midnight Green"]},
    "iPhone SE (2nd gen)": {"memories": ["64", "128", "256"], "colors": ["Black", "White", "PRODUCT RED"]},
    "iPhone 12": {"memories": ["64", "128", "256"], "colors": ["Black", "White", "Blue", "Green", "Purple", "PRODUCT RED"]},
    "iPhone 12 mini": {"memories": ["64", "128", "256"], "colors": ["Black", "White", "Blue", "Green", "Purple", "PRODUCT RED"]},
    "iPhone 12 Pro": {"memories": ["128", "256", "512"], "colors": ["Silver", "Graphite", "Gold", "Pacific Blue"]},
    "iPhone 12 Pro Max": {"memories": ["128", "256", "512"], "colors": ["Silver", "Graphite", "Gold", "Pacific Blue"]},
    "iPhone 13": {"memories": ["128", "256", "512"], "colors": ["Midnight", "Starlight", "Blue", "Pink", "Green", "PRODUCT RED"]},
    "iPhone 13 mini": {"memories": ["128", "256", "512"], "colors": ["Midnight", "Starlight", "Blue", "Pink", "Green", "PRODUCT RED"]},
    "iPhone 13 Pro": {"memories": ["128", "256", "512", "1TB"], "colors": ["Silver", "Graphite", "Gold", "Sierra Blue", "Alpine Green"]},
    "iPhone 13 Pro Max": {"memories": ["128", "256", "512", "1TB"], "colors": ["Silver", "Graphite", "Gold", "Sierra Blue", "Alpine Green"]},
    "iPhone SE (3rd gen)": {"memories": ["64", "128", "256"], "colors": ["Midnight", "Starlight", "PRODUCT RED"]},
    "iPhone 14": {"memories": ["128", "256", "512"], "colors": ["Midnight", "Starlight", "Blue", "Purple", "Yellow", "PRODUCT RED"]},
    "iPhone 14 Plus": {"memories": ["128", "256", "512"], "colors": ["Midnight", "Starlight", "Blue", "Purple", "Yellow", "PRODUCT RED"]},
    "iPhone 14 Pro": {"memories": ["128", "256", "512", "1TB"], "colors": ["Space Black", "Silver", "Gold", "Deep Purple"]},
    "iPhone 14 Pro Max": {"memories": ["128", "256", "512", "1TB"], "colors": ["Space Black", "Silver", "Gold", "Deep Purple"]},
    "iPhone 15": {"memories": ["128", "256", "512"], "colors": ["Black", "Blue", "Pink", "Yellow", "Green"]},
    "iPhone 15 Plus": {"memories": ["128", "256", "512"], "colors": ["Black", "Blue", "Pink", "Yellow", "Green"]},
    "iPhone 15 Pro": {"memories": ["128", "256", "512", "1TB"], "colors": ["Black Titanium", "White Titanium", "Blue Titanium", "Natural Titanium"]},
    "iPhone 15 Pro Max": {"memories": ["256", "512", "1TB"], "colors": ["Black Titanium", "White Titanium", "Blue Titanium", "Natural Titanium"]},
    "iPhone 16": {"memories": ["128", "256", "512"], "colors": ["Blue", "Pink", "Yellow", "Black", "White"]},
    "iPhone 16 Plus": {"memories": ["128", "256", "512"], "colors": ["Blue", "Pink", "Yellow", "Black", "White"]},
    "iPhone 16 Pro": {"memories": ["256", "512", "1TB", "2TB"], "colors": ["Desert Titanium", "Natural Titanium", "Black Titanium", "White Titanium"]},
    "iPhone 16 Pro Max": {"memories": ["256", "512", "1TB", "2TB"], "colors": ["Desert Titanium", "Natural Titanium", "Black Titanium", "White Titanium"]},
    "iPhone 17": {"memories": ["128", "256", "512"], "colors": ["Midnight", "Starlight", "Azure", "Rose", "Forest"]},
    "iPhone 17 Plus": {"memories": ["128", "256", "512"], "colors": ["Midnight", "Starlight", "Azure", "Rose", "Forest"]},
    "iPhone 17 Pro": {"memories": ["256", "512", "1TB", "2TB"], "colors": ["Titanium Black", "Titanium White", "Ocean Titanium", "Sand Titanium"]},
    "iPhone 17 Pro Max": {"memories": ["256", "512", "1TB", "2TB"], "colors": ["Titanium Black", "Titanium White", "Ocean Titanium", "Sand Titanium"]},
}


def build_grid_keyboard(items, row_size=3):
    keyboard, row = [], []
    for i, item in enumerate(items, start=1):
        row.append(InlineKeyboardButton(item, callback_data=item))
        if i % row_size == 0:
            keyboard.append(row)
            row = []
    if row:
        keyboard.append(row)
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    context.user_data["photos"] = []  
    keyboard = build_grid_keyboard(list(CATALOG.keys()))
    if update.message:
        await update.message.reply_text("Привіт! Оберіть модель iPhone:", reply_markup=keyboard)
    return CHOOSING_MODEL


def calculate_deduction(condition, battery):
    if 8 <= condition <= 10:
        if battery >= 95:
            return 2500
        elif 90 <= battery < 95:
            return 3000
        elif 85 <= battery < 90:
            return 4000
        elif 60 <= battery < 85:
            return 4500

    elif 5 <= condition < 8:
        if battery >= 95:
            return 5500
        elif 90 <= battery < 95:
            return 6500
        elif 85 <= battery < 90:
            return 7000
        elif 20 <= battery < 85:
            return 10000

    elif 1 <= condition < 5:
        if battery >= 95:
            return 16000
        elif 90 <= battery < 95:
            return 15000
        elif 85 <= battery < 90:
            return 15000
        elif 20 <= battery < 85:
            return 17000

    return 0

async def send_to_admin(context: ContextTypes.DEFAULT_TYPE, user_id: int, text: str, photos: list):

    for admin in ADMIN_IDS:
        try:
            if photos:

                media = [InputMediaPhoto(media=file_id) for file_id in photos]
                if len(media) == 1:
 
                    await context.bot.send_photo(chat_id=admin, photo=photos[0])
                else:
                    await context.bot.send_media_group(chat_id=admin, media=media)

            keyboard = InlineKeyboardMarkup([
                [
                    InlineKeyboardButton("+", callback_data=f"plus_{user_id}"),
                    InlineKeyboardButton("-", callback_data=f"minus_{user_id}")
                ]
            ])

            user = await context.bot.get_chat(user_id)
            if getattr(user, "username", None):
                keyboard = InlineKeyboardMarkup([
                    [
                        InlineKeyboardButton("+", callback_data=f"plus_{user_id}"),
                        InlineKeyboardButton("-", callback_data=f"minus_{user_id}")
                    ],
                    [InlineKeyboardButton("✉️ Написати користувачу", url=f"https://t.me/{user.username}")]
                ])
            await context.bot.send_message(chat_id=admin, text=text, reply_markup=keyboard)
        except Exception as e:
            logger.exception("Помилка при надсиланні адміну: %s", e)


async def admin_response(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    action, user_id_str = query.data.split("_")
    user_id = int(user_id_str)

    if action == "plus":
        msg = "✅ Адмін підтвердив оцінку."
    else:
        msg = "❌ Адмін відхилив оцінку."


    try:
        await context.bot.send_message(chat_id=user_id, text=msg)
    except Exception:
        logger.exception("Не вдалось надіслати повідомлення користувачу.")

    try:
        await query.edit_message_reply_markup(None)
        await query.edit_message_text(query.message.text + f"\n\nАдмін натиснув: {msg}")
    except Exception:
        logger.exception("Не вдалось оновити повідомлення адміна.")

# ---------- Панік ----------
async def check_panic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    txt = update.message.text.lower().strip()

    if txt not in ["так", "ні"]:
        await update.message.reply_text("Введіть Так або Ні.")
        return CHECK_PANIC

    if txt == "так":
        context.user_data["panic"] = "так"

        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("✔ Узгоджено", callback_data="panic_ok")],
            [InlineKeyboardButton("📞 Зв’язатися з адміном",
                                  url=f"https://t.me/{ADMIN_USERNAME}")]
        ])

        await update.message.reply_text(
            "🚫 Панік! Зверніться до адміністратора.",
            reply_markup=keyboard
        )
        return WAIT_PANIC_APPROVE

    # Панік = ні
    context.user_data["panic"] = "ні"

    colors = CATALOG[context.user_data["model"]]["colors"]
    await update.message.reply_text("Оберіть колір:", reply_markup=build_grid_keyboard(colors))
    return CHOOSING_COLOR

async def panic_approved(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()


    context.user_data["panic"] = "так (узгоджено з адміністратором)"

    colors = CATALOG[context.user_data["model"]]["colors"]
    await query.edit_message_text(
        "Панік узгоджено.\nОберіть колір:",
        reply_markup=build_grid_keyboard(colors)
    )
    return CHOOSING_COLOR


async def start_photo_upload_after_condition(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()
    msg = query.message

    photos = context.user_data.get("photos", [])
    if len(photos) >= 3:
        await query.edit_message_text("❗ Ви вже додали 3 фото. Переходимо до наступного кроку.")
        await msg.reply_text("Ємність батареї (0–100):")
        return ENTER_BATTERY


    await query.edit_message_text(
        f"Надішліть фото корпусу (макс 3). Ви вже додали: {len(photos)}.\n"
        "Надішліть фото у вигляді повідомлень. Коли закінчите — натисніть ▶ Продовжити."
    )
    kb = InlineKeyboardMarkup([[InlineKeyboardButton("▶ Продовжити", callback_data="photos_done")]])
    await msg.reply_text("Коли закінчите — натисніть ▶ Продовжити", reply_markup=kb)
    return PHOTO_UPLOAD


async def get_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photos = context.user_data.get("photos", [])

    if len(photos) >= 3:
        await update.message.reply_text("❗ Ви вже додали максимум 3 фото.")
        await update.message.reply_text("Ємність батареї (0–100):")
        return ENTER_BATTERY

    if not update.message.photo:
        await update.message.reply_text("Надішліть, будь ласка, фотографію або натисніть ▶ Продовжити.")
        return PHOTO_UPLOAD

    photo = update.message.photo[-1]
    file_id = photo.file_id 
    photos.append(file_id)
    context.user_data["photos"] = photos

    await update.message.reply_text(f"Фото збережено ({len(photos)}/3).")


    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("📸 Додати ще фото", callback_data="add_photo")],
        [InlineKeyboardButton("▶ Продовжити", callback_data="photos_done")]
    ])
    await update.message.reply_text("Додати ще чи продовжити?", reply_markup=kb)


    if len(photos) >= 3:
        await update.message.reply_text("Додано 3 фото — переходимо далі.")
        await update.message.reply_text("Ємність батареї (0–100):")
        return ENTER_BATTERY

    return PHOTO_UPLOAD


async def photos_done(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text("Гаразд — переходимо до наступного кроку.")
    # Далі просимо користувача ввести ємність батареї
    await query.message.reply_text("Ємність батареї (0–100):")
    return ENTER_BATTERY


async def choosing_model(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    model = query.data
    if model not in CATALOG:
        await query.edit_message_text("Помилка. Натисніть /start")
        return ConversationHandler.END
    context.user_data["model"] = model
    # reset photos for new model
    context.user_data["photos"] = []
    await query.edit_message_text(
        f"Модель: {model}\nОберіть памʼять:",
        reply_markup=build_grid_keyboard(CATALOG[model]["memories"])
    )
    return CHOOSING_MEMORY

async def choosing_memory(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    memory = query.data
    model = context.user_data["model"]
    if memory not in CATALOG[model]["memories"]:
        await query.edit_message_text("Помилка вибору памʼяті.")
        return CHOOSING_MEMORY
    context.user_data["memory"] = memory
    sims = ["Physical SIM", "eSIM", "Dual SIM"]
    await query.edit_message_text(
        f"{model} — {memory}GB\nОберіть SIM:", reply_markup=build_grid_keyboard(sims)
    )
    return CHOOSING_SIM

async def choosing_sim(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    context.user_data["sim"] = query.data
    await query.edit_message_text("Вкажіть стан телефону (1–10):")
    return ENTER_CONDITION

async def enter_condition(update: Update, context: ContextTypes.DEFAULT_TYPE):
    txt = update.message.text.strip()
    if not txt.isdigit() or not (1 <= int(txt) <= 10):
        await update.message.reply_text("Введіть число 1–10.")
        return ENTER_CONDITION
    context.user_data["condition"] = int(txt)


    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("📸 Додати фото корпусу", callback_data="add_photo")],
        [InlineKeyboardButton("▶ Продовжити без фото", callback_data="photos_done")]
    ])
    await update.message.reply_text(
        "Можете додати до 3 фото корпусу пристрою (наприклад: задня панель, боки, пошкодження).",
        reply_markup=kb
    )
    return PHOTO_UPLOAD

async def enter_battery(update: Update, context: ContextTypes.DEFAULT_TYPE):
    txt = update.message.text.strip()
    if not txt.isdigit() or not (0 <= int(txt) <= 100):
        await update.message.reply_text("Введіть від 0 до 100.")
        return ENTER_BATTERY
    context.user_data["battery"] = int(txt)
    await update.message.reply_text("Панік? (Так/Ні)")
    return CHECK_PANIC

async def choosing_color(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    context.user_data["color"] = query.data
    await query.edit_message_text("Вкажіть кількість цього кольору:")
    return ENTER_COLOR_QTY

async def enter_color_qty(update: Update, context: ContextTypes.DEFAULT_TYPE):
    txt = update.message.text.strip()
    if not txt.isdigit():
        await update.message.reply_text("Введіть число.")
        return ENTER_COLOR_QTY
    context.user_data["color_qty"] = int(txt)
    await update.message.reply_text("Загальна кількість цієї памʼяті:")
    return ENTER_TOTAL_QTY

async def enter_total_qty(update: Update, context: ContextTypes.DEFAULT_TYPE):
    txt = update.message.text.strip()
    if not txt.isdigit():
        await update.message.reply_text("Введіть число.")
        return ENTER_TOTAL_QTY
    context.user_data["total_qty"] = int(txt)
    await update.message.reply_text("Продажна (ідеальна) ціна:")
    return ENTER_IDEAL_PRICE

async def enter_ideal_price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    txt = update.message.text.strip()
    if not txt.isdigit():
        await update.message.reply_text("Введіть число для ціни.")
        return ENTER_IDEAL_PRICE

    ideal = int(txt)
    deduction = calculate_deduction(
        context.user_data["condition"],
        context.user_data["battery"]
    )
    final = max(0, ideal - deduction)

    user = update.message.from_user
    user_identity = (
        f"@{user.username}" if getattr(user, "username", None) else f"{user.first_name or 'ID:'+str(user.id)}"
    )


    photos = context.user_data.get("photos", [])
    photo_text = ""
    if photos:

        photo_text = "\n📸 Фото (file_id):\n" + "\n".join(photos) + "\n"

    result = (
        f"👤 Користувач: {user_identity}\n\n"
        f"📱 {context.user_data.get('model','—')} — {context.user_data.get('memory','—')}GB\n"
        f"📶 SIM: {context.user_data.get('sim','—')}\n"
        f"⚠️ Панік: {context.user_data.get('panic','ні')}\n"
        f"⭐ Стан: {context.user_data.get('condition','—')}/10\n"
        f"🔋 Батарея: {context.user_data.get('battery','—')}%\n"
        f"🎨 Колір: {context.user_data.get('color','—')}\n"
        f"📦 Кількість кольору: {context.user_data.get('color_qty','—')}\n"
        f"📦 Загальна кількість: {context.user_data.get('total_qty','—')}\n"
        f"💰 Продажна ціна: {ideal} грн\n"
        f"➖ Віднімання: {deduction} грн\n"
        f"🏁 Фінал: {final} грн"
    )


    await send_to_admin(context, update.message.from_user.id, result, photos)


    await update.message.reply_text("Оціночний звіт сформовано та відправлено адміністратору.")
    await update.message.reply_text(result)

    context.user_data.clear()
    return ConversationHandler.END

async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text("Скасовано.", reply_markup=ReplyKeyboardRemove())
    return ConversationHandler.END


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            CHOOSING_MODEL: [CallbackQueryHandler(choosing_model)],
            CHOOSING_MEMORY: [CallbackQueryHandler(choosing_memory)],
            CHOOSING_SIM: [CallbackQueryHandler(choosing_sim)],
            ENTER_CONDITION: [MessageHandler(filters.TEXT & ~filters.COMMAND, enter_condition)],
            PHOTO_UPLOAD: [
                MessageHandler(filters.PHOTO, get_photo),
                CallbackQueryHandler(start_photo_upload_after_condition, pattern="^add_photo$"),
                CallbackQueryHandler(photos_done, pattern="^photos_done$"),
            ],
            ENTER_BATTERY: [MessageHandler(filters.TEXT & ~filters.COMMAND, enter_battery)],
            CHECK_PANIC: [MessageHandler(filters.TEXT & ~filters.COMMAND, check_panic)],
            WAIT_PANIC_APPROVE: [CallbackQueryHandler(panic_approved, pattern="panic_ok")],
            CHOOSING_COLOR: [CallbackQueryHandler(choosing_color)],
            ENTER_COLOR_QTY: [MessageHandler(filters.TEXT & ~filters.COMMAND, enter_color_qty)],
            ENTER_TOTAL_QTY: [MessageHandler(filters.TEXT & ~filters.COMMAND, enter_total_qty)],
            ENTER_IDEAL_PRICE: [MessageHandler(filters.TEXT & ~filters.COMMAND, enter_ideal_price)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
        allow_reentry=True
    )


    app.add_handler(CallbackQueryHandler(admin_response, pattern="^(plus|minus)_"))


    app.add_handler(conv)

    logger.info("Бот запущено...")
    app.run_polling()

if __name__ == "__main__":
    main()
