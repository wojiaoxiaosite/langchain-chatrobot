from src.chatbot.chatbot import Chatbot


def main():
    """示例使用聊天机器人"""
    print("=== LangChain 聊天机器人示例 ===")
    
    # 初始化聊天机器人
    chatbot = Chatbot()
    
    # 添加系统提示
    chatbot.add_system_message("你是一个友好的聊天机器人，能够回答用户的问题并提供帮助。")
    
    print("请输入您的问题，输入 'exit' 退出。")
    
    while True:
        # 获取用户输入
        user_input = input("用户: ")
        
        if user_input.lower() == "exit":
            print("再见！")
            break
        
        # 获取AI回复
        response = chatbot.get_response(user_input)
        print(f"AI: {response}")


if __name__ == "__main__":
    main()
