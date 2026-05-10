from fastapi import FastAPI, Header, HTTPException
from sqlalchemy import select
from bot.configs.settings import get_settings
from bot.database.db import SessionLocal
from bot.models.entities import User

app = FastAPI(title='VPN Bot API')


@app.get('/health')
async def health():
    return {'ok': True}


@app.get('/users/{telegram_id}')
async def user_info(telegram_id: int, x_api_token: str = Header(default='')):
    if x_api_token != get_settings().api_token:
        raise HTTPException(status_code=401, detail='Unauthorized')
    async with SessionLocal() as session:
        user = await session.scalar(select(User).where(User.telegram_id == telegram_id))
    if not user:
        raise HTTPException(status_code=404, detail='Not found')
    return {'telegram_id': user.telegram_id, 'status': user.status.value, 'expires_at': user.expires_at}
