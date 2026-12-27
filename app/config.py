from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Free, open-source models served locally by Ollama (https://ollama.com)
    ollama_url: str = 'http://127.0.0.1:11434'
    chat_model: str = 'qwen2.5:1.5b-instruct'
    vision_model: str = 'moondream'
    embed_model: str = 'all-minilm'
    # Vector database (free tier). Without a key, the local copy is searched instead.
    pinecone_api_key: str = ''
    pinecone_index: str = 'medical-agent-demo-384'
    # Optional web search (free tier). Leave empty to turn it off.
    tavily_api_key: str = ''
    api_token: str = ''
    allowed_origins: str = 'http://localhost:8000,http://127.0.0.1:8000'
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')


settings = Settings()
