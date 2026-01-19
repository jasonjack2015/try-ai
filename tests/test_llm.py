from src.api.llm_client import get_completion

print("=== 测试 DeepSeek ===")
try:
    response = get_completion("中国的首都是哪里？", provider="deepseek")
    print(f"DeepSeek: {response}\n")
except Exception as e:
    print(f"DeepSeek 错误: {e}\n")

print("=== 测试 Claude ===")
try:
    response = get_completion("中国的首都是哪里？", provider="claude")
    print(f"Claude: {response}\n")
except Exception as e:
    print(f"Claude 错误: {e}\n")

print("=== 测试豆包 ===")
try:
    response = get_completion("中国的首都是哪里？", provider="doubao")
    print(f"豆包: {response}\n")
except Exception as e:
    print(f"豆包错误: {e}\n")

print("=== 测试文心一言 ===")
try:
    response = get_completion("中国的首都是哪里？", provider="ernie")
    print(f"文心一言: {response}\n")
except Exception as e:
    print(f"文心一言错误: {e}\n")

print("=== 测试多轮对话 ===")
try:
    messages = [
        {"role": "user", "content": "你好，我叫小明"},
        {"role": "assistant", "content": "你好小明，很高兴认识你！"},
        {"role": "user", "content": "我叫什么名字？"}
    ]
    from src.api.llm_client import get_completion_from_messages
    response = get_completion_from_messages(messages, provider="ernie")
    print(f"多轮对话: {response}")
except Exception as e:
    print(f"多轮对话错误: {e}")
