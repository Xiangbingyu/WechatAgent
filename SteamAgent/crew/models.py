from crewai import LLM
from dotenv import load_dotenv
import os

load_dotenv()

sllm = LLM(
    model="glm-4-plus",
    base_url="https://open.bigmodel.cn/api/paas/v4",
    temperature=0.1,
    api_key=os.getenv("ZHIPU_API_KEY")
)

wllm = LLM(
    model="glm-4-plus",
    base_url="https://open.bigmodel.cn/api/paas/v4",
    temperature=0.7,
    api_key=os.getenv("ZHIPU_API_KEY")
)
