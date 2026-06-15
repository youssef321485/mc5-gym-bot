import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# إعدادات التسجيل لمراقبة الأخطاء
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# ضع التوكن الخاص بك هنا بدلاً من القوسين
TOKEN = "8864172869:AAHvWRs8xUEAO7IdYQVzyvQ2Z2GjmHRN7ek"

# رسالة الترحيب الرئيسية والقائمة
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [InlineKeyboardButton("📍 موقع الجيم", callback_query_data='location'),
         InlineKeyboardButton("💰 أسعار الاشتراكات", callback_query_data='prices')],
        [InlineKeyboardButton("🕒 مواعيد العمل", callback_query_data='schedule'),
         InlineKeyboardButton("🍎 خبير التغذية الصحّية", callback_query_data='nutrition')],
        [InlineKeyboardButton("📞 تواصل معنا", callback_query_data='contact')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_text = (
        "👋 **أهلاً بك في بوت MC5 gym الرسمي!**\n\n"
        "يسعدنا تواصلك معنا. نحن هنا لمساعدتك في الوصول إلى فورمة أحلامك بجودة واحترافية عالية. 💪🔥\n\n"
        "👇 اختر من القائمة أدناه لمعرفة التفاصيل:"
    )
    
    # التحقق مما إذا كان الطلب من أمر /start أو من ضغطة زر للعودة
    if update.message:
        await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode='Markdown')
    elif update.callback_query:
        await update.callback_query.message.edit_text(welcome_text, reply_markup=reply_markup, parse_mode='Markdown')

# معالجة الضغط على الأزرار
async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    
    back_keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("🔙 العودة للقائمة الرئيسية", callback_query_data='main_menu')]])

    if query.data == 'location':
        text = (
            "📍 **موقع الجيم:**\n\n"
            "📌 كفرالشيخ | بلطيم | شارع صلاح دعدور | برج ابوعيد - الدور الثاني.\n\n"
            "تشرفنا في أي وقت! 🏃‍♂️💨"
        )
        await query.message.edit_text(text, reply_markup=back_keyboard, parse_mode='Markdown')

    elif query.data == 'prices':
        text = (
            "💰 **قائمة أسعار الاشتراكات في MC5 gym:**\n\n"
            "🎟️ **الاشتراك بالحصة:** متاح (يرجى الاستفسار من الإدارة)\n"
            "🔢 **اشتراك 8 حصص:** 150 جنية مصري\n"
            "🔢 **اشتراك 12 حصة:** 250 جنية مصري\n"
            "🔢 **اشتراك 16 حصة:** 300 جنية مصري\n"
            "🔢 **اشتراك 26 حصة:** 400 جنية مصري\n\n"
            "🌐 **الاشتراك الأونلاين (Online Coaching):**\n"
            "متاح متابعة خاصة وتصميم جداول مخصصة، ولكن بأسعار وأنظمة أخرى (تواصل مع الكابتن للتفاصيل). 📈"
        )
        await query.message.edit_text(text, reply_markup=back_keyboard, parse_mode='Markdown')

    elif query.data == 'schedule':
        text = (
            "🕒 **مواعيد العمل في الجيم:**\n\n"
            "الجيم مفتوح **24 ساعة** على مدار اليوم ⏰ ولكن مقسم كالتالي:\n\n"
            "🙋‍♀️ **فترة السيدات:** من الساعة 11:00 ظهراً حتى الساعة 4:00 عصراً.\n"
            "🙋‍♂️ **فترة الرجال:** باقي أوقات اليوم (على مدار الـ 24 ساعة خارج وقت السيدات).\n\n"
            "تنورنا في وقتك المفضل! 💪"
        )
        await query.message.edit_text(text, reply_markup=back_keyboard, parse_mode='Markdown')

    elif query.data == 'nutrition':
        # أزرار فرعية لقسم التغذية لزيادة الاحترافية
        nutrition_keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("💪 وجبات ضخامة عضلية", callback_query_data='bulking'),
             InlineKeyboardButton("🔥 وجبات تنشيف وحرق دهون", callback_query_data='shredding')],
            [InlineKeyboardButton("💡 نصائح عامة وتنبيهات", callback_query_data='nutrition_tips')],
            [InlineKeyboardButton("🔙 العودة للقائمة الرئيسية", callback_query_data='main_menu')]
        ])
        text = (
            "🍎 **أهلاً بك في قسم خبير التغذية لـ MC5 gym!**\n\n"
            "التغذية هي 70% من النتيجة! اختر هدفك الحالي لتقديم النصائح والوجبات المناسبة لك:"
        )
        await query.message.edit_text(text, reply_markup=nutrition_keyboard, parse_mode='Markdown')

    # الأقسام الفرعية للتغذية
    elif query.data == 'bulking':
        text = (
            "💪 **نظام الضخامة العضلية (زيادة الوزن العضلي):**\n\n"
            "يجب أن تأكل سعرات حرارية أعلى من احتياجك اليومي مع التركيز على الكربوهيدرات المعقدة والبروتين:\n\n"
            "🍳 **الفطور:** 4 بيضات مسلوقة + 100 غرام شوفان بالحليب والموز وعسل النحل.\n"
            "🍗 **الغداء:** 200 غرام صدور دجاج مشوية + طبق أرز كبير (250 غرام) + طبق سلطة خضراء.\n"
            "🥔 **سناك:** بطاطس مسلوقة أو مشوية + حفصة مكسرات أو سوداني.\n"
            "🐟 **العشاء:** علبة تونة مصفاة من الزيت + 2 رغيف عيش سن أو بلدي + جبنة قريش.\n\n"
            "⚠️ *تنبيه: اشرب ما لا يقل عن 3 إلى 4 لتر ماء يومياً لترطيب العضلات.*"
        )
        await query.message.edit_text(text, reply_markup=back_keyboard, parse_mode='Markdown')

    elif query.data == 'shredding':
        text = (
            "🔥 **نظام التنشيف وحرق الدهون (إبراز العضلات):**\n\n"
            "يجب تناول سعرات أقل من احتياجك مع الحفاظ على نسبة بروتين عالية جداً لعدم خسارة العضل:\n\n"
            "🍳 **الفطور:** 3 بياض بيض + بيضة كاملة مسلوقة + قطعة جبن قريش (100 غرام) + خيار وخس.\n"
            "🥩 **الغداء:** 200 غرام سمك مشوي أو صدور دجاج + 5 معالق أرز مسلوق أو بطاطا مسلوقة صغيرة.\n"
            "🍏 **سناك:** ثمرة تفاح أخضر + فنجان قهوة خضراء أو شاي أسود بدون سكر.\n"
            "🥛 **العشاء:** علبة زبادي لايت (قليل الدسم) + عصره ليمون + قطعة جبن قريش.\n\n"
            "⚠️ *تنبيه: اقطع السكر الأبيض تماماً وقلل الملح والزيوت والمقليات لأقصى درجة.*"
        )
        await query.message.edit_text(text, reply_markup=back_keyboard, parse_mode='Markdown')

    elif query.data == 'nutrition_tips':
        text = (
            "💡 **أهم نصائح خبير التغذية للاعبي الجيم:**\n\n"
            "1️⃣ **وجبة قبل التمرين (بـ 2-3 ساعات):** يجب أن تحتوي على كربوهيدرات معقدة (مثل الموز، الشوفان، أو الأرز) لتمدك بالطاقة أثناء رفع الأوزان.\n"
            "2️⃣ **وجبة بعد التمرين:** ركز فيها على البروتين سريع الامتصاص (دجاج، لحم، تونة، بيض) لإعادة بناء الألياف العضلية الممزقة.\n"
            "3️⃣ **النوم:** العضلات لا تنمو في الجيم بل تنمو أثناء النوم العميق! نم من 7 إلى 8 ساعات ليلاً.\n"
            "4️⃣ **الاستمرارية:** الدايت غير القاسي والمستمر أفضل بمليون مرة من دايت قاسي تتركه بعد أسبوع."
        )
        await query.message.edit_text(text, reply_markup=back_keyboard, parse_mode='Markdown')

    elif query.data == 'contact':
        text = (
            "📞 **قنوات الاتصال والتواصل مع إدارة MC5 gym:**\n\n"
            "يسعدنا الرد على استفساراتك مكالمات أو واتساب عبر الأرقام التالية:\n\n"
            "👤 **الكابتن / [اسم صاحب الرقم الأول هنا]**\n"
            "📱 رقم الهاتف: `01234567890`\n\n"
            "👤 **الإدارة / [اسم صاحب الرقم الثاني هنا]**\n"
            "📱 رقم الهاتف: `01234567891`\n\n"
            "📥 يمكنك أيضاً حجز موعد زيارتك الأول عبر التواصل مع هذه الأرقام مباشرة!"
        )
        await query.message.edit_text(text, reply_markup=back_keyboard, parse_mode='Markdown')

    elif query.data == 'main_menu':
        await start(update, context)

def main() -> None:
    # تشغيل البوت وربطه بسيرفرات تليجرام
    application = Application.builder().token(TOKEN).build()

    # إضافة الأوامر والأزرار للبوت
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_click))

    # بدء استقبال الرسائل والعمل بشكل مستمر
    application.run_polling()

if __name__ == '__main__':
    main()
