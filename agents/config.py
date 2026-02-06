
from langchain_ollama import ChatOllama

MANAGER_MODEL = "qwen3"
# DEVELOPER_MODEL = "qwen3-coder:30b"
DEVELOPER_MODEL ="gpt-oss:20b"
base_url = "http://localhost:11434"


manager_llm = ChatOllama(model=MANAGER_MODEL ,  base_url=base_url , reasoning=True , temperature=0.5)

developer_llm = ChatOllama(model= DEVELOPER_MODEL , base_url=base_url, temperature=0.8)






