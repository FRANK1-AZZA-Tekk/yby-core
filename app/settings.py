"""Configuração tipada do orquestrador YBY Core (host process)."""

from __future__ import annotations

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    yby_local_model: str = "qwen2.5:3b-instruct-q4_K_M"
    yby_num_ctx: int = 2048
    ollama_base_url: str = "http://127.0.0.1:11434"
    ollama_embed_model: str = "nomic-embed-text"

    yby_cloud_model: str = "openai/gpt-4o-mini"
    openrouter_api_key: str = ""
    yby_allow_cloud: bool = False
    yby_private_mode: bool = False

    mem0_url: str = "http://127.0.0.1:8888"
    mem0_api_key: str = ""
    mem0_user_id: str = "yby-local"

    qdrant_url: str = "http://127.0.0.1:6333"
    qdrant_api_key: str = ""
    qdrant_knowledge_collection: str = "yby_knowledge"
    qdrant_embedding_dims: int = 768

    open_notebook_api_url: str = "http://127.0.0.1:5055"
    searxng_url: str = "http://127.0.0.1:8080"
    n8n_webhook_base_url: str = "http://127.0.0.1:5678/webhook"
    mqtt_http_url: str = "http://127.0.0.1:8081/publish"
    mqtt_topic_allowlist: str = "yby/#"

    yby_allowed_root: str = ""
    yby_api_token: str = ""
    yby_require_auth: bool = False
    yby_audit_log_path: str = ""

    cors_origins: str = "http://127.0.0.1:8000,http://localhost:8000"

    @property
    def mqtt_allow_patterns(self) -> list[str]:
        return [p.strip() for p in self.mqtt_topic_allowlist.split(",") if p.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
