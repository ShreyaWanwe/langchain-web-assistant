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

## Setup

1. Clone this repo:
   ```bash
   git clone https://github.com/your-username/langchain-web-assistant.git
   cd langchain-web-assistant
   ```
2. Create & activate a virtual environment:
    ```bash
    python -m venv chatbot_env
    source chatbot_env/bin/activate   # Linux/Mac
    chatbot_env\Scripts\activate      # Windows
    ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Add your API key in a .env file:
   ```bash
   TOGETHER_API_KEY=your_api_key_here
   ```
5. Run the chatbot:
   ```bash
   python main.py
   ```

