from langchain_core.prompts import ChatPromptTemplate

from src.api.llm_client import get_completion

response = get_completion("中国的首都是哪里", provider="claude")
print(response)


