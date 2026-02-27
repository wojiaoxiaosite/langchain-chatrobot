import unittest
from src.chatbot.chatbot import Chatbot


class TestChatbot(unittest.TestCase):
    """测试聊天机器人类"""
    
    def setUp(self):
        """设置测试环境"""
        self.chatbot = Chatbot()
    
    def test_init(self):
        """测试初始化"""
        self.assertIsNotNone(self.chatbot)
        self.assertEqual(len(self.chatbot.messages), 0)
    
    def test_add_system_message(self):
        """测试添加系统消息"""
        self.chatbot.add_system_message("测试系统消息")
        self.assertEqual(len(self.chatbot.messages), 1)
    
    def test_add_user_message(self):
        """测试添加用户消息"""
        self.chatbot.add_user_message("测试用户消息")
        self.assertEqual(len(self.chatbot.messages), 1)
    
    def test_add_ai_message(self):
        """测试添加AI消息"""
        self.chatbot.add_ai_message("测试AI消息")
        self.assertEqual(len(self.chatbot.messages), 1)
    
    def test_clear_history(self):
        """测试清除对话历史"""
        self.chatbot.add_user_message("测试消息")
        self.assertEqual(len(self.chatbot.messages), 1)
        self.chatbot.clear_history()
        self.assertEqual(len(self.chatbot.messages), 0)


if __name__ == "__main__":
    unittest.main()
