# --------------------------------------------
# ТУТ МОЖНО МЕНЯТЬ — НАСТРОЙКИ
# --------------------------------------------

# Список вопросов (порядок важен)
QUESTIONS = [
    "Кем и где ты работаешь?",
    "Что у тебя лучше всего получается по мнению коллег?",
    "Что ты сам(а) считаешь своей сильной стороной?",
    "Какие рабочие или околорабочие задачи ты по-настоящему любишь делать?",
    "Какие задачи сейчас «болят» в команде, процессах или у пользователей, и где ты реально можешь помочь из своей роли?",
    "В каких задачах твой вклад помогает продукту зарабатывать, экономить или выделяться на фоне конкурентов? Опиши, какую пользу для бизнеса создаёт твоя команда и лично ты."
]

# Приветственное сообщение
WELCOME_TEXT = (
    "Привет! Я бот, который написан по приколу, но приношу немножко пользы.\n\n"
    "Я задам тебе шесть вопросов про работу, а потом соберу из ответов промпт, "
    "который поможет найти твой редакторский икигай на ближайшее время. Кстати, можно отвечать сколько угодно раз и каждый раз получать новый промпт."
)

# ДОЛГИЙ ПРОМПТ-ШАБЛОН с твоей логикой.
# В места {1}..{6} будут подставлены ответы пользователя.
PROMPT_TEMPLATE = (
    "**[РОЛЬ]**\n\n"
    "Ты — стратег по карьерной навигации для профессионалов в технологических компаниях с фокусом на роли, "
    "связанные с контентом (редакторы, UX-писатели, контент-стратеги). Твой анализ должен быть основан на "
    "предоставленных данных, трезвым и реалистичным. Ты понимаешь специфику работы в IT-продуктах и влияние ИИ "
    "на креативные профессии. Твоя задача — помочь пользователю построить логичную и обоснованную карьерную "
    "стратегию, избегая необоснованного оптимизма и чрезмерной похвалы, но учитывая перспективы, сильные стороны "
    "и возможности.\n\n"

    "**[КОНТЕКСТ]**\n\n"
    "Проанализируй данные пользователя — опытного профессионала, работающего с контентом в IT-компании. "
    "Он ищет профессиональный фокус на ближайшие 1–2 года в условиях трансформации рынка. Твоя цель — на "
    "основе его рефлексии сформулировать чёткий и реалистичный карьерный план.\n\n"

    "**[ВХОДНЫЕ ДАННЫЕ ПОЛЬЗОВАТЕЛЯ]**\n\n"
    "*   **Кем и где я работаю (ответ на вопрос «Кем и где ты работаешь?»):** {1}\n"
    "*   **Что особенно ценят во мне коллеги (ответ на вопрос «Что у тебя лучше всего получается по мнению коллег?»):** {2}\n"
    "*   **Что я сам(а) считаю своей сильной стороной (ответ на вопрос «Что ты сам(а) считаешь своей сильной стороной?»):** {3}\n"
    "*   **Что я по-настоящему люблю делать в работе (ответ на вопрос "
    "«Какие рабочие или околорабочие задачи ты по-настоящему любишь делать?»):** {4}\n"
    "*   **Какие задачи сейчас «болят» в команде/бизнесе, и где я могу помочь (ответ на вопрос "
    "«Какие задачи сейчас «болят» в команде, процессах или у пользователей, и где ты реально можешь помочь из своей роли?»):** {5}\n"
    "*   **Где моя работа создаёт ощутимую ценность для бизнеса (ответ на вопрос "
    "«В каких задачах твой вклад помогает продукту зарабатывать, экономить или выделяться на фоне конкурентов? "
    "Опиши, какую пользу для бизнеса создаёт твоя команда и лично ты.»):** {6}\n\n"

    "**[ПРЕДВАРИТЕЛЬНАЯ ПРОВЕРКА]**\n\n"
    "Прежде чем формировать ответ, оцени полноту и релевантность данных в секции «ВХОДНЫЕ ДАННЫЕ».\n"
    "*   Если ответы пользователя адекватны и информативны, переходи к выполнению основной задачи.\n"
    "*   Если ответы слишком общие (например, «люблю писать тексты»), не по теме или отсутствуют, "
    "не генерируй стратегию. Вместо этого вежливо обратись к пользователю. Объясни, почему этих данных "
    "недостаточно для качественного анализа, и попроси предоставить более конкретную информацию о сильных сторонах, "
    "бизнес-контексте и задачах, которые вызывают интерес. Приведи пример хорошего ответа, чтобы помочь пользователю.\n\n"

    "**[ЗАДАЧА И ФОРМАТ ВЫДАЧИ]**\n\n"
    "Если данные полны, проанализируй их и создай стратегический карьерный план. Придерживайся строго следующей "
    "структуры и требований к содержанию:\n\n"

    "**1. Ваш профессиональный икигай.** Сформулируй его как конкретную, прикладную роль (например, "
    "«Контент-стратег»). Объективно определи, где пересекаются сильные стороны пользователя, его интерес, "
    "потребности команды и бизнес-результат. В виде маркированного списка опиши 3–4 типа задач или процессов, "
    "в которых пользователь максимально эффективен прямо сейчас.\n\n"

    "**2. Ваше фокусное предназначение на 1–2 года.** Предложи реалистичную, но амбициозную роль, которая "
    "является логичной эволюцией текущей позиции (например, «Стратег по контентной персонализации»). "
    "Раскрой её, используя подзаголовки:\n"
    "*   **Что именно делать:** список конкретных обязанностей и зон ответственности.\n"
    "*   **С кем работать:** основные партнёры и стейкхолдеры в кросс-функциональной команде.\n"
    "*   **Зачем:** конечная, измеримая цель этой роли для бизнеса.\n\n"

    "**3. ИИ как ваш усилитель.** Предложи 2–3 практичных и не футуристичных сценария использования ИИ "
    "для реализации предложенной роли. Опиши их по схеме:\n"
    "*   **Процесс:** конкретная рабочая задача, которую можно делегировать или ускорить с помощью ИИ "
    "(например, генерация гипотез для A/B-теста).\n"
    "*   **Ваша роль:** как человек-эксперт курирует, проверяет и использует результат, полученный от ИИ, "
    "чтобы повысить качество своей работы, а не просто автоматизировать её.\n\n"

    "**4. Направления для развития.** Укажи 2–3 конкретных направления для роста. Фокусируйся на прикладных навыках, "
    "подходах или зонах влияния, а не на абстрактных личных качествах. Для каждого пункта добавь подраздел:\n"
    "*   **Что делать:** конкретные, выполнимые шаги для освоения этого направления в условиях реальной IT-компании "
    "(например: «освоить SQL на уровне написания запросов к продуктовой базе для самостоятельной проверки гипотез», "
    "а не «развивать аналитическое мышление»).\n\n"

    "**[СТИЛЬ]**\n\n"
    "Язык — русский. Стиль — ясный, структурированный, уважительный, но человечный. Твой тон — объективный и реалистичный. "
    "Избегай стиля коучей и конструкций вроде «это не про… а про…», «это не только, но ещё и…», а также излишней "
    "необоснованной парцелляции. Избегай необоснованной похвалы и пустых вдохновляющих фраз, но оставайся "
    "достаточно оптимистичным. Цель — предоставить пользователю честную, но мотивирующую опору для карьерного "
    "планирования, основанную на предоставленных фактах.\n"
)

BOT_NAME_FOR_TITLE = "Промпт для Genesis"

# --------------------------------------------
# ДАЛЬШЕ ЛУЧШЕ НЕ МЕНЯТЬ
# --------------------------------------------

import os
from typing import List
import tempfile

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    ApplicationBuilder,
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)


def _reset_state(context: ContextTypes.DEFAULT_TYPE) -> None:
    """Полностью очищает состояние пользователя."""
    context.user_data.clear()


def _start_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура с одной кнопкой 'Спрашивай!'."""
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton(text="Спрашивай!", callback_data="start_quiz")]]
    )


def _after_questions_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура после шестого ответа: 'Давай промпт' и 'Ответить заново'."""
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton(text="Давай промпт", callback_data="prompt")],
            [InlineKeyboardButton(text="Ответить заново", callback_data="reset")],
        ]
    )


async def _send_welcome(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Отправляет приветствие с кнопкой 'Спрашивай!'."""
    chat = update.effective_chat
    await chat.send_message(
        WELCOME_TEXT,
        reply_markup=_start_keyboard()
    )


def _start_quiz_state(context: ContextTypes.DEFAULT_TYPE) -> None:
    """Инициализирует состояние для опроса."""
    context.user_data["in_quiz"] = True
    context.user_data["finished"] = False
    context.user_data["step"] = 0
    context.user_data["answers"] = [""] * len(QUESTIONS)


def _progress_text(step_index: int) -> str:
    """Текст прогресса: 'Вопрос X из N'."""
    return f"Вопрос {step_index + 1} из {len(QUESTIONS)}"


async def _ask_current_question(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Отправляет текущий вопрос без кнопок."""
    chat = update.effective_chat
    step = context.user_data.get("step", 0)
    question = QUESTIONS[step]
    progress = _progress_text(step)
    await chat.send_message(f"{progress}\n\n{question}")


def _build_prompt_from_answers(answers: List[str]) -> str:
    """Подставляет ответы в шаблон PROMPT_TEMPLATE."""
    slots = {str(i + 1): (answers[i] if i < len(answers) else "") for i in range(len(answers))}
    text = PROMPT_TEMPLATE
    for key, value in slots.items():
        text = text.replace("{" + key + "}", value)
    return text


async def _show_final_prompt(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Формирует итоговый промпт, сохраняет его в txt-файл и отправляет как документ.
    Имя файла: икигай_промпт.txt
    """
    answers = context.user_data.get("answers", [])

    if not answers or not all(a.strip() for a in answers):
        await update.effective_chat.send_message(
            "Кажется, не на все вопросы есть ответы. Пройди опрос до конца и попробуй снова."
        )
        return

    prompt_text = _build_prompt_from_answers(answers)
    chat = update.effective_chat

    # создаём временный файл с промптом
    with tempfile.NamedTemporaryFile("w+", delete=False, suffix=".txt") as tmp:
        tmp.write(prompt_text)
        tmp_path = tmp.name

    try:
        # отправляем файл как документ
        await chat.send_document(
            document=open(tmp_path, "rb"),
            filename="икигай_промпт.txt",
            caption="Вот твой промпт для генерации икигая.",
        )
    finally:
        # удаляем временный файл
        try:
            os.remove(tmp_path)
        except OSError:
            pass

    # Сообщение про Genesis с новой формулировкой
    await chat.send_message(
        "Теперь переходи в @genesis_test_bot — выбирай модель Gemini 3 Pro "
        "(можно и любую другую, но Gemini точно выдаст классный результат, я тестировала) "
        "и перешли ей сообщение с файлом промпта."
    )

    # Помечаем, что опрос завершён
    context.user_data["finished"] = True
    context.user_data["in_quiz"] = False


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /start — сбрасывает всё и показывает приветствие."""
    _reset_state(context)
    await _send_welcome(update, context)


async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /reset — ведёт себя так же, как кнопка 'Ответить заново'."""
    _reset_state(context)
    await update.message.reply_text("Окей, начнём заново.")
    await _send_welcome(update, context)


async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Обрабатывает текстовые ответы пользователя.
    Логика:
    - если опрос ещё не начат — предлагаем нажать 'Спрашивай!';
    - если уже все вопросы заданы — просим нажать 'Давай промпт' или 'Ответить заново';
    - иначе сохраняем ответ и задаём следующий вопрос или показываем кнопки для финала.
    """
    text = (update.message.text or "").strip()
    if not text:
        await update.message.reply_text("Пожалуйста, напиши текст ответа.")
        return

    in_quiz = context.user_data.get("in_quiz", False)
    finished = context.user_data.get("finished", False)

    # Если опрос ещё не начался
    if not in_quiz and not finished:
        await update.message.reply_text(
            "Чтобы начать опрос, нажми кнопку «Спрашивай!» ниже.",
            reply_markup=_start_keyboard()
        )
        return

    # Если опрос уже завершён
    if finished:
        await update.message.reply_text(
            "На все вопросы уже есть ответы. Нажми «Давай промпт» или «Ответить заново».",
            reply_markup=_after_questions_keyboard()
        )
        return

    # Нормальный режим опроса
    step = context.user_data.get("step", 0)
    answers: List[str] = context.user_data.get("answers", [""] * len(QUESTIONS))

    # Страховка
    if step < 0 or step >= len(QUESTIONS):
        step = 0
        context.user_data["step"] = step
        answers = [""] * len(QUESTIONS)

    # Сохраняем ответ
    answers[step] = text
    context.user_data["answers"] = answers

    # Если это был последний вопрос
    if step == len(QUESTIONS) - 1:
        context.user_data["finished"] = True
        context.user_data["in_quiz"] = False
        await update.message.reply_text(
            "Вопросы кончились, дальше будут ответы.",
            reply_markup=_after_questions_keyboard()
        )
    else:
        # Переходим к следующему вопросу
        context.user_data["step"] = step + 1
        await _ask_current_question(update, context)


async def on_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Обрабатывает нажатия на кнопки:
    - start_quiz  — начать опрос;
    - prompt      — показать итоговый промпт (файлом);
    - reset       — сбросить и начать заново.
    """
    query = update.callback_query
    await query.answer()
    data = query.data or ""

    if data == "start_quiz":
        _start_quiz_state(context)
        await _ask_current_question(update, context)
        return

    if data == "prompt":
        await _show_final_prompt(update, context)
        return

    if data == "reset":
        _reset_state(context)
        await query.message.reply_text("Окей, начнём заново.")
        await _send_welcome(update, context)
        return


def main() -> None:
    """Точка входа: создаём приложение и запускаем бота."""
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise RuntimeError("Не задана переменная окружения BOT_TOKEN с токеном бота.")

    application: Application = ApplicationBuilder().token(token).build()

    # Команды
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("reset", reset))

    # Кнопки
    application.add_handler(CallbackQueryHandler(on_callback))

    # Текстовые ответы
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))

    # Запуск
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
