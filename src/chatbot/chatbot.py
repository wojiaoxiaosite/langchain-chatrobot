from langchain_community.chat_models import ChatTongyi
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from .config import settings


class Chatbot:
    """聊天机器人类"""
    
    def __init__(self):
        """初始化聊天机器人"""
        self.llm = ChatTongyi(
            dashscope_api_key=settings.dashscope_api_key,
            model=settings.model_name,
            temperature=settings.temperature
        )
        self.messages = []
    
    def add_system_message(self, content: str):
        """添加系统消息"""
        self.messages.append(SystemMessage(content=content))
    
    def add_user_message(self, content: str):
        """添加用户消息"""
        self.messages.append(HumanMessage(content=content))
    
    def add_ai_message(self, content: str):
        """添加AI消息"""
        self.messages.append(AIMessage(content=content))
    
    def get_response(self, user_input: str) -> str:
        """获取AI回复"""
        # 添加用户消息
        self.add_user_message(user_input)
        
        # 获取AI回复
        response = self.llm.invoke(self.messages)
        
        # 添加AI回复到消息历史
        self.add_ai_message(response.content)
        
        return response.content
    
    def clear_history(self):
        """清除对话历史"""
        self.messages = []
