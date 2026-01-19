import os
from typing import List, Dict, Optional
from openai import OpenAI
import httpx
from src.api.base_client import BaseLLMClient


class DeepSeekClient(BaseLLMClient):
    
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None, proxy: Optional[str] = None):
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        endpoint = os.getenv("DEEPSEEK_ENDPOINT")
        
        if endpoint:
            self.base_url = f"https://api.deepseek.com/{endpoint}"
        else:
            self.base_url = base_url or os.getenv("DEEPSEEK_API_BASE", "https://api.deepseek.com/v1")
        
        self.proxy = proxy or os.getenv("HTTP_PROXY")
        
        if self.proxy:
            self.client = OpenAI(
                api_key=self.api_key,
                base_url=self.base_url,
                http_client=httpx.Client(proxy=self.proxy)
            )
        else:
            self.client = OpenAI(
                api_key=self.api_key,
                base_url=self.base_url
            )
    
    def chat_completion(
        self, 
        messages: List[Dict[str, str]], 
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> str:
        model = model or os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
        
        response = self.client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs
        )
        return response.choices[0].message.content
    
    def get_available_models(self) -> List[str]:
        return ["deepseek-chat", "deepseek-coder"]
