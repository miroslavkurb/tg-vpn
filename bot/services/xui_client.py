import json
import uuid
import httpx
from bot.configs.settings import get_settings


class XUIClient:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.client = httpx.AsyncClient(base_url=self.settings.xui_base_url, timeout=15)

    async def login(self) -> None:
        await self.client.post('/login', data={'username': self.settings.xui_username, 'password': self.settings.xui_password})

    async def create_client(self, inbound_id: int, email: str) -> dict:
        client_id = str(uuid.uuid4())
        payload = {
            'id': inbound_id,
            'settings': json.dumps({'clients': [{'id': client_id, 'email': email, 'flow': 'xtls-rprx-vision'}]}),
        }
        await self.client.post('/panel/api/inbounds/addClient', json=payload)
        return {'uuid': client_id}

    async def delete_client(self, inbound_id: int, client_uuid: str) -> None:
        await self.client.post(f'/panel/api/inbounds/{inbound_id}/delClient/{client_uuid}')

    async def close(self) -> None:
        await self.client.aclose()
