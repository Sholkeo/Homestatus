import logging
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandObject
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery, Message, BotCommand, ChatMemberUpdated
from aiogram.utils.markdown import hbold
 
logging.basicConfig(level=logging.INFO)

user_status = {}

API_TOKEN='7574228412:AAHtnkLzcc_H08xogTSYk6e0U-zLgH6WsOo'
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

ADMINS = [781984721]

inline_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Узнать статус", callback_data="act1")]
    ]
)

async def set_bot_commands(bot: Bot):
    commands = [
        BotCommand(command="start", description="Запустить бота"),
    ]
    await bot.set_my_commands(commands)

async def on_startup(bot: Bot):
    await set_bot_commands(bot)

dp.startup.register(on_startup)

@dp.chat_member()
async def on_bot_added(update: ChatMemberUpdated):
    if update.old_chat_member.status == "left" and update.new_chat_member.status == "member":
        chat = update.chat
        await bot.send_message(
            chat.id,
            "🤖 Бот добавлен в группу!\n"
            f"ID чата: {chat.id}\n"
            f"Название: {chat.title}\n"
            "Используйте /status чтобы узнать где сейчас Иван"
        )

@dp.message(Command("statusset"), F.from_user.id.in_(ADMINS))
async def statusset(message: types.Message, command: CommandObject):
    try:
        if not command.args:
            await message.answer("Используйте: /statuset 0 или 1")
            return
            
        user_input = int(command.args.split()[0])
    
        if user_input in (0, 1):
            user_status['ivan'] = user_input
            await message.answer(f"Статус установлен: {'дома' if user_input == 1 else 'не дома'}")
        else:
            await message.answer("Допустимые значения: 0 или 1")
            
    except ValueError:
        await message.answer("Введите число: /statusset 1")

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Меню:", reply_markup=inline_kb)

@dp.callback_query(F.data == "act1")
async def handle_act1(callback: types.CallbackQuery):
    ivan_status = user_status.get('ivan', 0) 
    
    if ivan_status == 1:
        text = "Иван спизди сам дома"
    else:
        text = "Иван спизди сам не дома"
    
    await callback.message.edit_text(text)
    await callback.answer()

@dp.message(Command("status"))
async def handle_act1(callback: types.CallbackQuery):
    ivan_status = user_status.get('ivan', 0) 
    
    if ivan_status == 1:
        text = "Иван спизди сам дома"
    else:
        text = "Иван спизди сам не дома"
    
    await callback.message.edit_text(text)
    await callback.answer()



async def main():
    await dp.start_polling(bot,
    timeout=300,          
    relax=5,              
    allowed_updates=["message", "callback_query"])

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())