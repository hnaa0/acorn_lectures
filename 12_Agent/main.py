from dotenv import load_dotenv
import os
from openai import OpenAI
# from anthropic import Anthropic

load_dotenv()

def main():
    print("Hello from 12-agent!")
    api_key = os.getenv('OPENAI_API_KEY')
    client = OpenAI(api_key=api_key)

    response = client.responses.create(
        model='gpt-5.4-mini',   # 또는 gpt-4o
        input = '''What is the capital of korea?'''
    )
    print(response.output_text)

# ==================== 클로드 ====================
    # client = Anthropic()
    
    # response = client.messages.create(
    #     model = 'claude-sonnet-4-6',
    #     max_tokens = 1024,
    #     messages = [
    #         {'role': 'user',
    #          'content': '''What is the capital of korea?'''},
    #     ]
    # )
    # print(response.content)


if __name__ == "__main__":
    main()
