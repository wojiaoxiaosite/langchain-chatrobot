# LangChain Chatbot

一个基于 LangChain 和 OpenAI API 构建的聊天机器人项目。

## 功能特性

- ✅ 基于 LangChain 和 OpenAI API
- ✅ 支持对话历史管理
- ✅ 提供 Streamlit 网页界面
- ✅ 命令行示例
- ✅ 单元测试

## 项目结构

```
langchain-chatrobot/
├── src/
│   └── chatbot/
│       ├── config.py        # 配置管理
│       ├── chatbot.py       # 聊天机器人核心逻辑
│       └── utils.py         # 工具函数
├── examples/
│   └── example_usage.py     # 示例使用脚本
├── tests/
│   └── test_chatbot.py      # 测试文件
├── app.py                   # Streamlit 主应用
├── requirements.txt         # 依赖包
├── .env                     # 环境变量
├── .env.example             # 环境变量示例
└── README.md                # 项目文档
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 文件为 `.env`，并填写你的 OpenAI API Key：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```
# OpenAI API Key
OPENAI_API_KEY=your-openai-api-key

# Model Configuration
MODEL_NAME=gpt-3.5-turbo
TEMPERATURE=0.7
```

### 3. 运行应用

#### 3.1 Streamlit 网页界面

```bash
streamlit run app.py
```

#### 3.2 命令行示例

```bash
python examples/example_usage.py
```

## 使用方法

### Streamlit 网页界面

1. 打开浏览器访问 Streamlit 提供的本地地址（通常是 http://localhost:8501）
2. 在聊天输入框中输入你的问题
3. 查看 AI 的回复
4. 可以使用侧边栏的「清除对话历史」按钮来重置对话

### 命令行示例

1. 运行示例脚本
2. 输入你的问题，按回车键
3. 查看 AI 的回复
4. 输入 `exit` 退出程序

## 测试

运行单元测试：

```bash
python -m pytest tests/test_chatbot.py -v
```

## 技术栈

- **Python 3.8+**
- **LangChain** - 用于构建 LLM 应用的框架
- **OpenAI API** - 提供 GPT 模型
- **Streamlit** - 用于构建网页界面
- **Pydantic** - 用于数据验证和配置管理

## 注意事项

- 确保你有有效的 OpenAI API Key
- 本项目使用的是 OpenAI 的 gpt-3.5-turbo 模型，你可以根据需要在 `.env` 文件中修改模型名称
- 请注意 API 调用的费用，避免过度使用导致费用过高

## 贡献

欢迎提交 Issue 和 Pull Request 来改进这个项目！

## 许可证

本项目采用 MIT 许可证。
