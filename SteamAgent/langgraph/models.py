from langchain_community.chat_models import ChatZhipuAI
from dotenv import load_dotenv
import os

load_dotenv()

sllm = ChatZhipuAI(
    model="glm-4.7",
    temperature=0.1,
    api_key=os.getenv("ZHIPU_API_KEY")
)

wllm = ChatZhipuAI(
    model="glm-4.7",
    temperature=0.7,
    api_key=os.getenv("ZHIPU_API_KEY")
)
