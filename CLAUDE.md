# CLAUDE.md

本文件为 Claude Code (claude.ai/code) 提供在此代码库中工作的指导。

## 项目概述

这是一个基于 Python 的 AI 应用开发学习项目。重点是通过调用大模型 API（OpenAI、Claude 等）来构建 AI 应用，而不是从头训练模型。开发者主要是 Java 开发者，正在转向 Python AI 开发。

## 项目结构

```
try-ai/
├── data/               # 用户数据和知识库
├── models/             # 本地模型文件（如需要）
├── prompts/            # 提示词模板库
├── notebooks/          # Jupyter 实验笔记本
├── src/                # 源代码
│   ├── agents/         # AI Agent 实现
│   ├── prompts/        # 提示词管理
│   ├── tools/          # AI 工具（搜索、计算器等）
│   ├── api/            # 大模型 API 客户端
│   ├── data/           # 数据处理
│   ├── models/         # 模型配置
│   └── utils/          # 工具函数
├── examples/           # 完整应用示例
│   ├── chatbot/
│   ├── rag_app/
│   └── agent_app/
├── tests/              # 单元测试
├── config/             # 配置文件
├── logs/               # 应用日志
└── scripts/            # 可执行脚本
```

## 开发命令

### 环境设置
```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt

# 设置环境变量
cp .env.example .env
# 编辑 .env 并添加你的 API 密钥
```

### 运行应用
```bash
# 运行聊天机器人
python scripts/run_chatbot.py

# 构建 RAG 知识库
python scripts/build_knowledge_base.py

# 启动 Jupyter 进行实验
jupyter notebook
```

### 测试
```bash
# 运行所有测试
pytest tests/

# 运行特定测试文件
pytest tests/test_agents.py

# 运行并生成覆盖率报告
pytest --cov=src tests/
```

### 代码质量
```bash
# 格式化代码
black src/

# 代码检查
flake8 src/
```

## 架构说明

### AI 应用架构

本项目遵循典型的 AI 应用架构：

1. **API 层** (`src/api/`)：大模型 API 的封装（OpenAI、Claude 等）
2. **Agent 层** (`src/agents/`)：AI 代理的业务逻辑
3. **工具层** (`src/tools/`)：代理可以调用的外部工具
4. **提示词层** (`src/prompts/`)：提示词模板管理
5. **数据层** (`src/data/`)：数据加载和向量嵌入

### 核心概念

- **大模型 API 调用**：使用 SDK 调用 OpenAI、Claude 或其他大模型 API
- **提示词工程**：编写有效的提示词以获得更好的响应
- **RAG（检索增强生成）**：结合向量搜索和大模型生成
- **AI Agent**：使用大模型 + 工具完成复杂任务的自主系统
- **LangChain**：构建 AI 应用的框架（类似 Java 的 Spring）

### Python 包结构

- 所有 `src/` 子目录都包含 `__init__.py` 文件，使其成为 Python 包
- 包内使用相对导入：`from .utils import logger`
- 从外部使用绝对导入：`from src.agents import ChatAgent`

### 虚拟环境

始终在虚拟环境 (venv) 中工作：
- 隔离项目依赖（类似 Maven 的本地仓库）
- 防止不同项目之间的冲突
- 使依赖管理更容易

### 配置管理

- 将 API 密钥存储在 `.env` 文件中（永远不要提交此文件）
- 使用 `python-dotenv` 加载环境变量
- 将配置与代码分离

## 给 Java 开发者的开发说明

### 与 Java 的主要区别

1. **动态类型**：无需声明变量类型
2. **缩进**：使用 4 个空格表示代码块（没有 `{}`）
3. **包系统**：使用 `__init__.py` 文件而不是包声明
4. **依赖管理**：`requirements.txt` 而不是 `pom.xml`
5. **虚拟环境**：必须使用 venv 进行隔离

### Python ↔ Java 对应关系

- `requirements.txt` ↔ `pom.xml`
- `venv/` ↔ Maven 本地仓库
- `.env` ↔ `application.properties`
- `pytest` ↔ JUnit
- `src/agents/` ↔ `com.xxx.service`
- `src/api/` ↔ `com.xxx.client`

### 常用模式

**API 客户端模式：**
```python
# 类似 Java 的 Retrofit/Feign 客户端
from openai import OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
```

**配置模式：**
```python
# 类似 Spring 的 @Value
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
```

**重试模式：**
```python
# 类似 Java 的 Spring Retry
from tenacity import retry, stop_after_attempt

@retry(stop=stop_after_attempt(3))
def call_api():
    return client.chat.completions.create(...)
```

## 重要提醒

1. **API 密钥安全**：永远不要将 API 密钥提交到 Git
2. **成本控制**：监控 API 使用量和 Token 消耗
3. **速率限制**：注意 API 速率限制
4. **虚拟环境**：工作前始终激活 venv
5. **提示词注入**：验证用户输入以防止恶意提示词

## 测试策略

- 为 `src/` 中的核心逻辑编写单元测试
- 使用 `pytest` 进行测试
- Mock API 调用以避免测试期间的成本
- 使用不同输入测试提示词

## 常见任务

### 添加新的大模型提供商

1. 在 `src/api/new_provider_client.py` 中创建客户端
2. 将 API 密钥添加到 `.env.example`
3. 在 `tests/test_api.py` 中编写测试
4. 更新文档

### 构建 RAG 应用

1. 将文档准备到 `data/raw/`
2. 使用 `src/data/embeddings.py` 处理和嵌入文档
3. 将向量存储到 ChromaDB
4. 创建检索逻辑
5. 结合大模型进行生成

### 创建 AI Agent

1. 在 `src/tools/` 中定义工具
2. 在 `src/agents/` 中创建代理类
3. 在 `prompts/` 中配置提示词
4. 实现决策循环
5. 添加测试

## 学习资源

- README.md 包含全面的学习路径
- 从 notebooks 开始进行实验
- 将成熟代码移至 `src/` 模块
- 参考 `examples/` 目录中的示例
