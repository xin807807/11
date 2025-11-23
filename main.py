import logging
import os
import random
import time

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ========= 基础配置 =========
BOT_TOKEN = os.getenv("BOT_TOKEN")
EXTERNAL_URL = os.getenv("EXTERNAL_URL", "https://poki.com")  # 外部娱乐资源，默认 poki

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


# ========= 主菜单 & 各子菜单 =========
def main_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("🎮 小游戏中心", callback_data="menu_games"),
        ],
        [
            InlineKeyboardButton("🌈 色彩互动", callback_data="menu_colors"),
            InlineKeyboardButton("🧠 脑力训练", callback_data="menu_brain"),
        ],
        [
            InlineKeyboardButton("✨ 娱乐工具", callback_data="menu_tools"),
            InlineKeyboardButton("⚔ 冒险任务", callback_data="menu_quest"),
        ],
        [
            InlineKeyboardButton("🔗 外部娱乐资源", callback_data="menu_links"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def games_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("✋ 石头剪刀布", callback_data="game_rps"),
            InlineKeyboardButton("🎲 掷骰子", callback_data="game_dice"),
        ],
        [
            InlineKeyboardButton("⚡ 反应测试", callback_data="game_reaction"),
            InlineKeyboardButton("🔢 数字记忆", callback_data="game_memory"),
        ],
        [
            InlineKeyboardButton("🧩 小谜语", callback_data="game_riddle"),
        ],
        [
            InlineKeyboardButton("🔗 小游戏网站（Poki）", url=EXTERNAL_URL),
        ],
        [
            InlineKeyboardButton("⬅ 返回主菜单", callback_data="menu_main"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def colors_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("🎨 今日幸运色", callback_data="color_lucky"),
            InlineKeyboardButton("🔮 色彩心情", callback_data="color_mood"),
        ],
        [
            InlineKeyboardButton("🟦 随机颜色", callback_data="color_random"),
            InlineKeyboardButton("🧩 色彩小游戏提示", callback_data="color_game"),
        ],
        [
            InlineKeyboardButton("⬅ 返回主菜单", callback_data="menu_main"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def brain_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("🧠 今日脑力任务", callback_data="brain_task"),
        ],
        [
            InlineKeyboardButton("🔢 数字记忆训练", callback_data="brain_memory"),
            InlineKeyboardButton("🎯 专注力测试", callback_data="brain_focus"),
        ],
        [
            InlineKeyboardButton("🧩 逻辑小谜题", callback_data="brain_puzzle"),
        ],
        [
            InlineKeyboardButton("⬅ 返回主菜单", callback_data="menu_main"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def tools_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("🎲 随机数字", callback_data="tool_number"),
            InlineKeyboardButton("😊 随机表情", callback_data="tool_emoji"),
        ],
        [
            InlineKeyboardButton("🔤 随机词语", callback_data="tool_word"),
            InlineKeyboardButton("📜 每日签文", callback_data="tool_quote"),
        ],
        [
            InlineKeyboardButton("⬅ 返回主菜单", callback_data="menu_main"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def quest_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("⚔ 今日冒险任务", callback_data="quest_task"),
        ],
        [
            InlineKeyboardButton("✨ 随机装备生成", callback_data="quest_item"),
            InlineKeyboardButton("🧱 随机关卡挑战", callback_data="quest_level"),
        ],
        [
            InlineKeyboardButton("🎲 冒险骰子", callback_data="quest_dice"),
        ],
        [
            InlineKeyboardButton("⬅ 返回主菜单", callback_data="menu_main"),
        ],
    ]
    return InlineKeyboardMarkup(quest_menu)


def links_menu() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton("🎮 小游戏网站（Poki）", url=EXTERNAL_URL),
        ],
        [
            InlineKeyboardButton("⬅ 返回主菜单", callback_data="menu_main"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


# ========= /start /help =========
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🎉 欢迎来到 UltimateFun 全面版娱乐工具 Bot！\n\n"
        "你可以体验：\n"
        "• 🎮 小游戏中心\n"
        "• 🌈 色彩互动\n"
        "• 🧠 脑力训练\n"
        "• ✨ 娱乐小工具\n"
        "• ⚔ 冒险任务系统\n"
        "• 🔗 外部娱乐资源（如小游戏网站）\n\n"
        "本机器人仅用于轻量娱乐，不包含任何敏感或金钱相关内容。"
    )
    if update.message:
        await update.message.reply_text(text, reply_markup=main_menu())
    else:
        await update.effective_chat.send_message(text, reply_markup=main_menu())


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📖 使用说明：\n\n"
        "/start  打开主菜单\n\n"
        "从主菜单进入不同中心：小游戏、色彩、脑力、工具、冒险任务等。\n"
        "本机器人适合娱乐使用，不涉及任何现实奖励或敏感内容。"
    )
    await update.message.reply_text(text)


# ========= Callback 按钮总路由 =========
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data
    await query.answer()

    # 菜单切换
    if data == "menu_main":
        await query.edit_message_text(
            "🏠 已返回主菜单：",
            reply_markup=main_menu(),
        )
        return
    if data == "menu_games":
        await query.edit_message_text("🎮 小游戏中心：", reply_markup=games_menu())
        return
    if data == "menu_colors":
        await query.edit_message_text("🌈 色彩互动中心：", reply_markup=colors_menu())
        return
    if data == "menu_brain":
        await query.edit_message_text("🧠 脑力训练中心：", reply_markup=brain_menu())
        return
    if data == "menu_tools":
        await query.edit_message_text("✨ 娱乐工具中心：", reply_markup=tools_menu())
        return
    if data == "menu_quest":
        await query.edit_message_text("⚔ 冒险任务中心：", reply_markup=quest_menu())
        return
    if data == "menu_links":
        await query.edit_message_text("🔗 外部娱乐资源：", reply_markup=links_menu())
        return

    # 子功能路由
    # 小游戏中心
    if data == "game_rps":
        await handle_game_rps(query, context)
        return
    if data == "game_dice":
        await handle_game_dice(query)
        return
    if data == "game_reaction":
        await handle_game_reaction(query, context)
        return
    if data == "game_memory":
        await handle_game_memory(query, context)
        return
    if data.startswith("game_memory_answer_"):
        await handle_game_memory_answer(query, context, data)
        return
    if data == "game_riddle":
        await handle_game_riddle(query)
        return

    # 色彩互动
    if data == "color_lucky":
        await handle_color_lucky(query)
        return
    if data == "color_mood":
        await handle_color_mood(query)
        return
    if data == "color_random":
        await handle_color_random(query)
        return
    if data == "color_game":
        await handle_color_game(query)
        return

    # 脑力训练
    if data == "brain_task":
        await handle_brain_task(query)
        return
    # brain_memory：重用 game_memory
    if data == "brain_memory":
        await handle_game_memory(query, context)
        return
    if data == "brain_focus":
        await handle_brain_focus(query, context)
        return
    if data == "brain_focus_click":
        await handle_brain_focus_click(query, context)
        return
    if data == "brain_puzzle":
        await handle_brain_puzzle(query)
        return

    # 娱乐工具
    if data == "tool_number":
        await handle_tool_number(query)
        return
    if data == "tool_emoji":
        await handle_tool_emoji(query)
        return
    if data == "tool_word":
        await handle_tool_word(query)
        return
    if data == "tool_quote":
        await handle_tool_quote(query)
        return

    # 冒险任务
    if data == "quest_task":
        await handle_quest_task(query)
        return
    if data == "quest_item":
        await handle_quest_item(query)
        return
    if data == "quest_level":
        await handle_quest_level(query)
        return
    if data == "quest_dice":
        await handle_quest_dice(query)
        return

    # 兜底
    await query.edit_message_text(
        "暂不支持的操作，请使用 /start 回到主菜单。",
        reply_markup=main_menu(),
    )


# ========= 小游戏中心功能 =========
async def handle_game_rps(query, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("✊ 石头", callback_data="game_rps_choice_rock"),
            InlineKeyboardButton("✋ 布", callback_data="game_rps_choice_paper"),
            InlineKeyboardButton("✌ 剪刀", callback_data="game_rps_choice_scissors"),
        ],
        [
            InlineKeyboardButton("⬅ 返回小游戏中心", callback_data="menu_games"),
        ],
    ]
    await query.edit_message_text(
        "✋ 石头剪刀布！请选择你的出拳：",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def handle_game_dice(query):
    point = random.randint(1, 6)
    text = f"🎲 你掷出了：{point} 点！\n\n可以再次点击“掷骰子”尝试不同结果。"
    await query.edit_message_text(text, reply_markup=games_menu())


async def handle_game_reaction(query, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["reaction_start"] = time.time()
    keyboard = [[InlineKeyboardButton("⚡ 现在点我！", callback_data="brain_focus_click")]]
    await query.edit_message_text(
        "⚡ 当你准备好时，立刻点击下面的按钮，看反应有多快！",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def handle_game_memory(query, context: ContextTypes.DEFAULT_TYPE):
    number = random.randint(100, 9999)
    context.user_data["memory_number"] = number
    keyboard = [
        [InlineKeyboardButton("我记住了，开始回答", callback_data=f"game_memory_answer_{number}")]
    ]
    await query.edit_message_text(
        f"🔢 请记住这个数字：\n\n👉 {number}\n\n准备好后点击按钮。",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def handle_game_memory_answer(query, context: ContextTypes.DEFAULT_TYPE, data: str):
    original = context.user_data.get("memory_number")
    try:
        user_answer = int(data.split("_")[-1])
    except ValueError:
        user_answer = None

    if original is None or user_answer is None:
        text = "测试出错，请在菜单中重新开始数字记忆。"
    elif user_answer == original:
        text = f"🎉 回答正确！你记住了：{original}"
    else:
        text = f"😆 不太对哦！正确答案是：{original}"

    await query.edit_message_text(text, reply_markup=games_menu())


async def handle_game_riddle(query):
    riddles = [
        "🧩 谜语：\n身穿绿衣裳，肚里水汪汪，生的子儿多，个个黑又香。（打一水果）\n\n👉 答案：西瓜",
        "🧩 谜语：\n一个孩子一只眼，黑夜在家白天玩。（打一日常用品）\n\n👉 答案：电灯泡",
        "🧩 谜语：\n小时青，老来黄，金色屋里藏骄阳。（打一农作物）\n\n👉 答案：稻谷",
    ]
    await query.edit_message_text(random.choice(riddles), reply_markup=games_menu())


# ========= 色彩互动功能 =========
async def handle_color_lucky(query):
    colors = [
        ("#FF5733", "🔥 热情橙红：今天适合行动和主动出击。"),
        ("#33A1FF", "💧 冷静蓝：保持冷静，会处理好很多事情。"),
        ("#28B463", "🌿 生机绿：适合调整状态，慢慢推进计划。"),
        ("#AF7AC5", "🔮 梦幻紫：灵感多多，适合想点新点子。"),
        ("#F7DC6F", "🌟 明亮黄：保持好心情，会更顺利。"),
    ]
    hex_code, desc = random.choice(colors)
    text = f"🎨 今日幸运色：{hex_code}\n\n{desc}"
    await query.edit_message_text(text, reply_markup=colors_menu())


async def handle_color_mood(query):
    moods = [
        "🔵 蓝色心情：适合安静思考，整理想法。",
        "🟢 绿色心情：适合放松和恢复精力。",
        "🟡 黄色心情：更活跃，适合社交聊天。",
        "🟣 紫色心情：富有想象力，适合创作。",
        "🔴 红色心情：充满干劲，适合行动。",
    ]
    await query.edit_message_text("🔮 色彩心情：\n\n" + random.choice(moods), reply_markup=colors_menu())


async def handle_color_random(query):
    r, g, b = random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)
    hex_code = f"#{r:02X}{g:02X}{b:02X}"
    text = (
        "🟦 随机颜色：\n\n"
        f"HEX：{hex_code}\n"
        f"RGB：({r}, {g}, {b})\n\n"
        "可以用来做头像配色、界面配色或简单灵感参考。"
    )
    await query.edit_message_text(text, reply_markup=colors_menu())


async def handle_color_game(query):
    games = [
        "🧩 色彩小游戏：尝试在周围找到 3 样相同颜色的物品。",
        "🎯 色彩挑战：选出你今天最喜欢的一种颜色，并坚持用它当主题。",
        "🌈 色彩任务：画一条简单的线条，用 3 种颜色涂一涂。",
        "🎨 配色练习：挑 2 种颜色，想象它们搭配在一起的感觉。",
    ]
    await query.edit_message_text("🌈 今日色彩小游戏：\n\n" + random.choice(games), reply_markup=colors_menu())


# ========= 脑力训练功能 =========
async def handle_brain_task(query):
    tasks = [
        "🧠 脑力任务：在心里从 50 倒数到 1。",
        "🧠 脑力任务：记住 3 个今天想做的事情，然后尝试全部完成。",
        "🧠 脑力任务：找一个安静的地方坐 1 分钟，只关注呼吸。",
        "🧠 脑力任务：回想今天让你开心的一件小事。",
    ]
    await query.edit_message_text("🧠 今日脑力任务：\n\n" + random.choice(tasks), reply_markup=brain_menu())


async def handle_brain_focus(query, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["focus_start"] = time.time()
    keyboard = [[InlineKeyboardButton("点击！", callback_data="brain_focus_click")]]
    await query.edit_message_text(
        "🎯 当你准备好时，立刻点击下面按钮，看看反应速度：",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def handle_brain_focus_click(query, context: ContextTypes.DEFAULT_TYPE):
    start = context.user_data.get("focus_start")
    if not start:
        text = "测试异常，请在菜单中重新开始专注力测试。"
    else:
        ms = int((time.time() - start) * 1000)
        text = f"🎯 你的反应时间：{ms} ms\n\n可以再次测试看看有没有提升。"
    await query.edit_message_text(text, reply_markup=brain_menu())


async def handle_brain_puzzle(query):
    puzzles = [
        "🧩 谜题：\n有一个 3 升杯和一个 5 升杯，怎么量出 4 升水？",
        "🧩 谜题：\n一只钟每天慢 10 分钟，几天后会慢满 1 小时？",
        "🧩 谜题：\n三个人分 3 块饼，每块都大小一样，怎么保证每人分到相同总量？",
    ]
    await query.edit_message_text(random.choice(puzzles), reply_markup=brain_menu())


# ========= 娱乐工具功能 =========
async def handle_tool_number(query):
    n = random.randint(0, 100)
    await query.edit_message_text(f"🎲 随机数字（0~100）：{n}", reply_markup=tools_menu())


async def handle_tool_emoji(query):
    emojis = ["😀", "😆", "😎", "🥳", "🤩", "🤗", "🫶", "🙌", "✨", "🔥", "🍀", "🌈", "⭐"]
    e = random.choice(emojis)
    await query.edit_message_text(f"😊 随机表情：{e}", reply_markup=tools_menu())


async def handle_tool_word(query):
    words = [
        "勇气", "平静", "专注", "温柔", "耐心",
        "成长", "创意", "坚持", "乐观", "放松",
    ]
    w = random.choice(words)
    await query.edit_message_text(f"🔤 随机词语：{w}", reply_markup=tools_menu())


async def handle_tool_quote(query):
    quotes = [
        "📜 今日一句：慢一点没关系，坚持下去就好。",
        "📜 今日一句：别忘了给自己一点鼓励。",
        "📜 今日一句：你已经比昨天更前进了一点点。",
        "📜 今日一句：认真生活，本身就是一种很酷的能力。",
    ]
    await query.edit_message_text(random.choice(quotes), reply_markup=tools_menu())


# ========= 冒险任务功能 =========
async def handle_quest_task(query):
    tasks = [
        "⚔ 今日冒险：整理一个小区域（桌面、文件夹等），让它焕然一新。",
        "⚔ 今日冒险：和一位朋友打个招呼，发一句问候。",
        "⚔ 今日冒险：完成一件你一直在拖延的小事情。",
        "⚔ 今日冒险：喝一杯水，当作恢复能量的“补给”。",
    ]
    await query.edit_message_text("⚔ 今日冒险任务：\n\n" + random.choice(tasks), reply_markup=quest_menu())


async def handle_quest_item(query):
    prefixes = ["远古的", "闪光的", "失落的", "神秘的", "轻便的", "普通的"]
    types = ["长剑", "魔杖", "护符", "斗篷", "戒指", "手套", "头盔"]
    suffixes = ["平衡", "勇气", "冷静", "灵感", "力量", "耐心"]

    item = f"{random.choice(prefixes)}{random.choice(types)}（+{random.choice(suffixes)}）"
    await query.edit_message_text(f"✨ 随机装备：\n\n👉 {item}", reply_markup=quest_menu())


async def handle_quest_level(query):
    levels = [
        "🧱 关卡：迷雾小路\n任务：安静地走动 30 秒，感受一下当下。",
        "🧱 关卡：森林入口\n任务：深呼吸 5 次，像角色恢复体力一样。",
        "🧱 关卡：村庄广场\n任务：找一件让你感到安心的物品，看一看。",
    ]
    await query.edit_message_text("🧱 随机关卡挑战：\n\n" + random.choice(levels), reply_markup=quest_menu())


async def handle_quest_dice(query):
    point = random.randint(1, 6)
    await query.edit_message_text(
        f"🎲 冒险骰子掷出：{point} 点！\n\n可以根据点数决定自己的小行动。",
        reply_markup=quest_menu(),
    )


# ========= 主入口 =========
def main():
    if not BOT_TOKEN:
        raise RuntimeError("❌ BOT_TOKEN 环境变量未设置！请在环境变量里配置 BOT_TOKEN。")

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CallbackQueryHandler(button_handler))

    logger.info("UltimateFun Bot 已启动。")
    app.run_polling()


if __name__ == "__main__":
    main()
