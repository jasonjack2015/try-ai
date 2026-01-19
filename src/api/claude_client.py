import os
from typing import List, Dict, Optional
from anthropic import Anthropic
import httpx
from src.api.base_client import BaseLLMClient


class ClaudeClient(BaseLLMClient):
    
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None, proxy: Optional[str] = None):
        self.api_key = api_key or os.getenv("ANTHROPIC_AUTH_TOKEN") or os.getenv("ANTHROPIC_API_KEY")
        self.base_url = base_url or os.getenv("ANTHROPIC_BASE_URL")
        self.proxy = proxy or os.getenv("HTTP_PROXY")
        
        client_kwargs = {"api_key": self.api_key}
        
        if self.base_url:
            client_kwargs["base_url"] = self.base_url
        
        if self.proxy:
            client_kwargs["http_client"] = httpx.Client(proxy=self.proxy)
        
        self.client = Anthropic(**client_kwargs)
    
    def chat_completion(
        self, 
        messages: List[Dict[str, str]], 
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> str:
        model = model or os.getenv("CLAUDE_MODEL", "claude-3-5-sonnet-20241022")
        max_tokens = max_tokens or 2000
        
        response = self.client.messages.create(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs
        )
        return response.content[0].text
    
    def get_available_models(self) -> List[str]:
        return [
            "claude-3-5-sonnet-20241022",
            "claude-3-opus-20240229",
            "claude-3-sonnet-20240229",
            "claude-3-haiku-20240307"
        ]
