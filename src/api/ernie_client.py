import os
import json
import time
from typing import List, Dict, Optional
import requests
from src.api.base_client import BaseLLMClient


class ErnieClient(BaseLLMClient):
    
    def __init__(self, api_key: Optional[str] = None, secret_key: Optional[str] = None, proxy: Optional[str] = None):
        self.api_key = api_key or os.getenv("ERNIE_API_KEY")
        self.secret_key = secret_key or os.getenv("ERNIE_SECRET_KEY")
        self.proxy = proxy or os.getenv("HTTP_PROXY")
        self.access_token = None
        self.token_expires = 0
    
    def _get_access_token(self) -> str:
        if self.access_token and time.time() < self.token_expires:
            return self.access_token
        
        token_url = f"https://aip.baidubce.com/oauth/2.0/token?grant_type=client_credentials&client_id={self.api_key}&client_secret={self.secret_key}"
        
        proxies = {"http": self.proxy, "https": self.proxy} if self.proxy else None
        
        response = requests.post(token_url, proxies=proxies)
        result = response.json()
        
        self.access_token = result["access_token"]
        self.token_expires = time.time() + result["expires_in"] - 60
        
        return self.access_token
    
    def chat_completion(
        self, 
        messages: List[Dict[str, str]], 
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> str:
        model = model or os.getenv("ERNIE_MODEL", "ernie-bot-4")
        
        model_map = {
            "ernie-bot-4": "completions_pro",
            "ernie-bot-3.5": "completions",
            "ernie-speed": "ernie-speed-128k",
            "ernie-tiny": "ernie-tiny-8k"
        }
        
        endpoint = model_map.get(model, "completions_pro")
        url = f"https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/{endpoint}?access_token={self._get_access_token()}"
        
        payload = {
            "messages": messages,
            "temperature": temperature,
            "top_p": 0.8,
            "penalty_score": 1.0
        }
        
        if max_tokens:
            payload["max_output_tokens"] = max_tokens
        
        proxies = {"http": self.proxy, "https": self.proxy} if self.proxy else None
        
        response = requests.post(url, json=payload, proxies=proxies)
        result = response.json()
        
        if "result" in result:
            return result["result"]
        else:
            raise Exception(f"文心一言API错误: {result}")
    
    def get_available_models(self) -> List[str]:
        return [
            "ernie-bot-4",
            "ernie-bot-3.5",
            "ernie-speed",
            "ernie-tiny"
        ]
