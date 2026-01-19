import os
from typing import List, Dict, Optional
from openai import OpenAI
import httpx
from src.api.base_client import BaseLLMClient


class DoubaoClient(BaseLLMClient):
    
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None, proxy: Optional[str] = None):
        self.api_key = api_key or os.getenv("DOUBAO_API_KEY")
        self.base_url = base_url or os.getenv("DOUBAO_API_BASE", "https://ark.cn-beijing.volces.com/api/v3")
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
        model = model or os.getenv("DOUBAO_MODEL", "doubao-pro-4k")
        
        response = self.client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs
        )
        return response.choices[0].message.content
    
    def get_available_models(self) -> List[str]:
        return ["doubao-pro-4k", "doubao-pro-32k", "doubao-lite-4k"]
