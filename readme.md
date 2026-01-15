# AI 应用开发学习项目

这是一个专注于 **AI 应用开发** 的 Python 项目，主要学习如何调用大模型 API 构建 AI 应用，而不是训练模型本身。

## 📁 项目目录结构说明

```
try-ai/
│
├── data/                          # 数据目录（用户数据、知识库等）
│   ├── raw/                       # 原始数据
│   ├── processed/                 # 处理后的数据
│   └── external/                  # 外部数据源
│
├── models/                        # 本地模型文件（如果使用本地模型）
│
├── prompts/                       # 提示词模板库
│   ├── system_prompts.yaml       # 系统提示词
│   ├── user_prompts.yaml         # 用户提示词模板
│   └── few_shot_examples.json    # Few-shot 示例
│
├── notebooks/                     # Jupyter Notebook 实验文件
│   ├── 01_api_basics.ipynb       # API 基础调用
│   ├── 02_prompt_engineering.ipynb  # 提示词工程
│   ├── 03_rag_demo.ipynb         # RAG 应用演示
│   └── 04_agent_demo.ipynb       # Agent 开发演示
│
├── src/                          # 源代码目录
│   ├── __init__.py
│   │
│   ├── agents/                   # AI Agent 实现
│   │   ├── __init__.py
│   │   ├── base_agent.py        # Agent 基类
│   │   └── chat_agent.py        # 对话 Agent
│   │
│   ├── prompts/                  # 提示词管理模块
│   │   ├── __init__.py
│   │   ├── loader.py            # 提示词加载器
│   │   └── templates.py         # 提示词模板类
│   │
│   ├── tools/                    # AI 工具函数
│   │   ├── __init__.py
│   │   ├── search.py            # 搜索工具
│   │   ├── calculator.py        # 计算器工具
│   │   └── web_scraper.py       # 网页爬取工具
│   │
│   ├── api/                      # API 接口层
│   │   ├── __init__.py
│   │   ├── openai_client.py     # OpenAI API 客户端
│   │   ├── claude_client.py     # Claude API 客户端
│   │   └── local_llm.py         # 本地模型接口
│   │
│   ├── data/                     # 数据处理模块
│   │   ├── __init__.py
│   │   ├── loader.py            # 数据加载
│   │   └── embeddings.py        # 向量化处理
│   │
│   ├── models/                   # 模型相关（主要是配置和封装）
│   │   ├── __init__.py
│   │   └── llm_config.py        # 大模型配置
│   │
│   └── utils/                    # 工具函数
│       ├── __init__.py
│       ├── logger.py            # 日志工具
│       └── helpers.py           # 辅助函数
│
├── examples/                     # 完整应用示例
│   ├── chatbot/                 # 聊天机器人示例
│   ├── rag_app/                 # RAG 应用示例
│   └── agent_app/               # Agent 应用示例
│
├── tests/                        # 单元测试
│   ├── __init__.py
│   ├── test_agents.py
│   └── test_tools.py
│
├── config/                       # 配置文件
│   ├── config.yaml              # 项目配置
│   └── api_keys.env.example     # API 密钥模板（不提交真实密钥）
│
├── logs/                         # 日志文件
│
├── scripts/                      # 可执行脚本
│   ├── run_chatbot.py           # 运行聊天机器人
│   └── build_knowledge_base.py  # 构建知识库
│
├── requirements.txt              # Python 依赖包
├── .env.example                  # 环境变量模板
├── .gitignore                    # Git 忽略配置
├── CLAUDE.md                     # Claude Code 指南
└── README.md                     # 本文件
```

## 🔧 开发流程（对比 Java）

### Python AI 应用 vs Java 应用开发

| Python AI 应用 | Java 应用 | 说明 |
|---------------|-----------|------|
| `src/agents/` | `com.xxx.service` | 业务逻辑层 |
| `src/api/` | `com.xxx.client` | 外部 API 客户端 |
| `src/utils/` | `com.xxx.util` | 工具类 |
| `requirements.txt` | `pom.xml` | 依赖管理 |
| `.env` | `application.properties` | 配置文件 |
| `venv/` | 本地 Maven 仓库 | 依赖隔离 |
| Jupyter Notebook | JShell / IDE | 交互式开发 |

## 🚀 快速开始

### 1. 环境准备

```bash
# 检查 Python 版本（需要 3.8+）
python --version

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置 API 密钥

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，填入你的 API 密钥
# OPENAI_API_KEY=your_key_here
# ANTHROPIC_API_KEY=your_key_here
```

### 3. 运行示例

```bash
# 运行聊天机器人
python scripts/run_chatbot.py

# 启动 Jupyter Notebook 学习
jupyter notebook
```

## 📦 核心 Python AI 应用开发库

### 必备库

| 库名 | 作用 | Java 类比 |
|-----|------|----------|
| **openai** | OpenAI API SDK | 类似 Retrofit/Feign |
| **anthropic** | Claude API SDK | API 客户端 |
| **langchain** | AI 应用开发框架 | 类似 Spring Framework |
| **langchain-community** | LangChain 社区扩展 | Spring Ecosystem |
| **python-dotenv** | 环境变量管理 | Spring Boot Config |
| **requests** | HTTP 请求库 | Apache HttpClient |
| **pydantic** | 数据验证 | Hibernate Validator |
| **tiktoken** | Token 计数工具 | - |

### 向量数据库（用于 RAG）

| 库名 | 说明 |
|-----|------|
| **chromadb** | 轻量级向量数据库 |
| **faiss-cpu** | Facebook 向量检索库 |
| **pinecone-client** | Pinecone 云服务 |
| **qdrant-client** | Qdrant 向量数据库 |

### 文档处理

| 库名 | 作用 |
|-----|------|
| **pypdf** | PDF 文件处理 |
| **beautifulsoup4** | HTML 解析 |
| **python-docx** | Word 文档处理 |

### 安装示例

```bash
# 基础 AI 应用开发环境
pip install openai anthropic langchain langchain-community python-dotenv

# 添加向量数据库支持
pip install chromadb

# 添加文档处理
pip install pypdf beautifulsoup4
```

## 📝 AI 应用开发核心概念（给 Java 开发者）

### 1. 大模型 API 调用

```python
# Python AI 应用
from openai import OpenAI
client = OpenAI(api_key="your-key")
response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Hello"}]
)
```

```java
// Java 类比（使用 Retrofit 调用 REST API）
@POST("/v1/chat/completions")
Call<ChatResponse> createChatCompletion(@Body ChatRequest request);
```

### 2. 提示词工程（Prompt Engineering）

- **系统提示词**：定义 AI 的角色和行为（类似设置服务的全局配置）
- **用户提示词**：具体的任务指令（类似方法调用参数）
- **Few-shot Learning**：提供示例让 AI 学习模式（类似提供测试用例）

### 3. RAG（检索增强生成）

**原理**: 从知识库检索相关内容 → 作为上下文传给大模型 → 生成回答

```
用户问题 → 向量化 → 向量数据库检索 → 构建提示词 → 调用大模型 → 返回结果
```

**类比 Java**: 类似于从数据库查询数据，然后用模板引擎渲染页面

### 4. AI Agent

**定义**: 能够自主决策、调用工具、完成复杂任务的 AI 系统

**组成**:
- **大模型**：决策大脑（类似业务逻辑层）
- **工具集**：可调用的函数（类似 Service 层）
- **记忆**：对话历史和状态（类似 Session）
- **规划器**：任务分解和执行（类似工作流引擎）

### 5. LangChain 框架

**作用**: AI 应用开发的全家桶框架（类似 Spring）

**核心组件**:
- **LLMs**: 大模型封装（类似 DAO 层）
- **Chains**: 链式调用（类似 Service 组合）
- **Agents**: 智能代理（类似 Controller + Service）
- **Memory**: 对话记忆（类似 Redis 缓存）
- **Tools**: 工具函数（类似工具类）

## 🎯 学习路径建议

### 阶段 1: 基础（1-2周）
1. Python 基础语法（快速过一遍即可）
2. 调用 OpenAI/Claude API 实现简单对话
3. 理解提示词工程基础
4. 完成一个简单的聊天机器人

### 阶段 2: 进阶（2-3周）
1. 学习 LangChain 框架
2. 实现 RAG 应用（文档问答系统）
3. 学习向量数据库的使用
4. 理解 Embedding 和相似度检索

### 阶段 3: 高级（3-4周）
1. 开发 AI Agent（能调用工具的智能助手）
2. 多轮对话管理
3. Function Calling / Tool Use
4. 部署 AI 应用（FastAPI + Docker）

### 阶段 4: 项目实战
- 智能客服系统
- 知识库问答系统
- 代码助手
- 自动化工作流 Agent

## 📚 推荐学习资源

### 官方文档
- [OpenAI API 文档](https://platform.openai.com/docs)
- [Anthropic Claude 文档](https://docs.anthropic.com)
- [LangChain 文档](https://python.langchain.com)
- [LangChain 中文文档](https://www.langchain.com.cn/)

### 教程和课程
- [吴恩达 ChatGPT Prompt Engineering](https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/)
- [LangChain 实战教程](https://github.com/liaokongVFX/LangChain-Chinese-Getting-Started-Guide)

### 开源项目参考
- [ChatGPT-Next-Web](https://github.com/ChatGPTNextWeb/ChatGPT-Next-Web)
- [Langchain-Chatchat](https://github.com/chatchat-space/Langchain-Chatchat)

## 💡 开发技巧

### 1. API 密钥管理
```python
# 使用 python-dotenv 管理密钥（类似 Spring Boot 的 application.properties）
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
```

### 2. Token 计数和成本控制
```python
import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")
tokens = encoding.encode("你的文本")
print(f"Token 数量: {len(tokens)}")
```

### 3. 错误处理和重试
```python
# 类似 Java 的 Spring Retry
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential())
def call_api():
    return client.chat.completions.create(...)
```

### 4. 日志记录
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("调用 API...")
```

## ⚠️ 注意事项

1. **API 密钥安全**: 永远不要将 API 密钥提交到 Git
2. **成本控制**: 注意 API 调用次数和 Token 消耗
3. **速率限制**: 大模型 API 有请求频率限制
4. **提示词注入**: 注意防范用户输入的恶意提示词
5. **数据隐私**: 不要将敏感数据发送给第三方 API

## 🔗 常用命令速查

```bash
# 虚拟环境
source venv/bin/activate        # 激活环境
deactivate                      # 退出环境

# 依赖管理
pip install package_name        # 安装包
pip freeze > requirements.txt   # 导出依赖
pip install -r requirements.txt # 安装所有依赖

# 运行
python script.py                # 运行脚本
jupyter notebook                # 启动 Notebook

# 测试
pytest tests/                   # 运行测试
```
