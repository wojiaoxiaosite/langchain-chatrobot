from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置类"""
    # DashScope 配置
    dashscope_api_key: str
    model_name: str = "qwen-turbo"
    temperature: float = 0.7
    
    # 应用配置
    app_name: str = "LangChain Chatbot"
    app_version: str = "1.0.0"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# 创建全局配置实例
settings = Settings()
