from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')

    bot_token: str = Field(alias='BOT_TOKEN')
    admin_ids: str = Field(alias='ADMIN_IDS')
    database_url: str = Field(alias='DATABASE_URL')
    redis_url: str = Field(alias='REDIS_URL')
    webhook_base_url: str = Field(alias='WEBHOOK_BASE_URL')
    webhook_path: str = Field(alias='WEBHOOK_PATH')
    use_webhook: bool = Field(default=False, alias='USE_WEBHOOK')

    xui_base_url: str = Field(alias='XUI_BASE_URL')
    xui_username: str = Field(alias='XUI_USERNAME')
    xui_password: str = Field(alias='XUI_PASSWORD')
    xui_inbound_ids: str = Field(alias='XUI_INBOUND_IDS')

    encryption_key: str = Field(alias='ENCRYPTION_KEY')
    payment_provider: str = Field(alias='PAYMENT_PROVIDER')
    api_token: str = Field(alias='API_TOKEN')

    @property
    def admin_id_list(self) -> list[int]:
        return [int(x.strip()) for x in self.admin_ids.split(',') if x.strip()]

    @property
    def inbound_id_list(self) -> list[int]:
        return [int(x.strip()) for x in self.xui_inbound_ids.split(',') if x.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
