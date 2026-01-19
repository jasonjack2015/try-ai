import os
from typing import List, Dict, Optional, Literal
from dotenv import load_dotenv
from src.api.base_client import BaseLLMClient
from src.api.deepseek_client import DeepSeekClient
from src.api.claude_client import ClaudeClient
from src.api.doubao_client import DoubaoClient
from src.api.ernie_client import ErnieClient

load_dotenv()

ProviderType = Literal["deepseek", "claude", "doubao", "ernie"]


class LLMClientFactory:
    _clients = {}
    
    @classmethod
    def get_client(cls, provider: ProviderType) -> BaseLLMClient:
        if provider not in cls._clients:
            if provider == "deepseek":
                cls._clients[provider] = DeepSeekClient()
            elif provider == "claude":
                cls._clients[provider] = ClaudeClient()
            elif provider == "doubao":
                cls._clients[provider] = DoubaoClient()
            elif provider == "ernie":
                cls._clients[provider] = ErnieClient()
            else:
                raise ValueError(f"Unsupported provider: {provider}")
        
        return cls._clients[provider]


def get_completion(
    prompt: str,
    provider: ProviderType = "deepseek",
    model: Optional[str] = None,
    temperature: float = 0.7,
    max_tokens: Optional[int] = None,
    **kwargs
) -> str:
    client = LLMClientFactory.get_client(provider)
    messages = [{"role": "user", "content": prompt}]
    return client.chat_completion(
        messages=messages,
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        **kwargs
    )


def get_completion_from_messages(
    messages: List[Dict[str, str]],
    provider: ProviderType = "ernie",
    model: Optional[str] = None,
    temperature: float = 0.7,
    max_tokens: Optional[int] = None,
    **kwargs
) -> str:
    client = LLMClientFactory.get_client(provider)
    return client.chat_completion(
        messages=messages,
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        **kwargs
    )
