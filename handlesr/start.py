from aiogram  import types, filters, Router
rt = Router()
@rt.message(filters.command("yordam"))
async def start_hand(msg: types.Message):
    await msg.answer("qanday yordam kerak hurmatli foydalanuvchi")