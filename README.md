# LangChain Web Assistant 

LangChain Web Assistant is a simple yet powerful chatbot that lets you interact with the content of any website by just providing its URL.

It scrapes the page, splits the text into chunks, embeds it using HuggingFace embeddings, stores it in a FAISS vector database, and lets you query it conversationally using Together AI’s LLaMA-3 model with memory support.

## Tech Stack:
- Backend / Orchestration: LangChain
- Embeddings: HuggingFace Sentence Transformers (all-MiniLM-L6-v2)
- Vector Database: FAISS (in-memory)
- LLM Provider: Together AI (LLaMA-3-8B-chat-hf)
- Memory: ConversationBufferMemory (LangChain)
- Language: Python 3
