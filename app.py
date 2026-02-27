import streamlit as st
from src.chatbot.chatbot import Chatbot
from src.chatbot.config import settings

# 设置页面配置
st.set_page_config(
    page_title=settings.app_name,
    page_icon="🤖",
    layout="wide"
)

# 初始化聊天机器人
if "chatbot" not in st.session_state:
    st.session_state.chatbot = Chatbot()
    # 添加系统提示
    st.session_state.chatbot.add_system_message(
        "你是一个友好的聊天机器人，能够回答用户的问题并提供帮助。"
    )

# 页面标题
st.title(f"{settings.app_name} v{settings.app_version}")

# 显示对话历史
for i, message in enumerate(st.session_state.chatbot.messages):
    if hasattr(message, "content"):
        if hasattr(message, "type"):
            if message.type == "human":
                with st.chat_message("user"):
                    st.write(message.content)
            elif message.type == "ai":
                with st.chat_message("assistant"):
                    st.write(message.content)

# 用户输入
user_input = st.chat_input("请输入您的问题...")

if user_input:
    # 显示用户消息
    with st.chat_message("user"):
        st.write(user_input)
    
    # 获取AI回复
    with st.chat_message("assistant"):
        response = st.session_state.chatbot.get_response(user_input)
        st.write(response)

# 侧边栏
with st.sidebar:
    st.header("设置")
    
    # 清除对话历史
    if st.button("清除对话历史"):
        st.session_state.chatbot.clear_history()
        st.rerun()
    
    # 显示应用信息
    st.header("关于")
    st.write(f"应用名称: {settings.app_name}")
    st.write(f"版本: {settings.app_version}")
    st.write("基于 LangChain 和 OpenAI API 构建")
