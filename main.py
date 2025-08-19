import os
from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import WebBaseLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_together import Together
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory

os.environ["USER_AGENT"] = "Mozilla/5.0"
load_dotenv()
together_api_key = os.getenv("TOGETHER_API_KEY")

def get_text_from_url(url):
    loader = WebBaseLoader(url)
    return loader.load()

def build_vectorstore(docs):
    splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    texts = splitter.split_documents(docs)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    return FAISS.from_documents(texts, embeddings)

def create_chatbot(url):
    docs = get_text_from_url(url)
    vectorstore = build_vectorstore(docs)

    llm = Together(
    model="meta-llama/Llama-3-8b-chat-hf",  # ✅ works out of the box
    temperature=0.3,
    max_tokens=512,
    together_api_key=os.environ["TOGETHER_API_KEY"]
)


    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
    qa_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(),
        memory=memory
    )
    return qa_chain

# -----------------
if __name__ == "__main__":
    url = "https://en.wikipedia.org/wiki/Albert_Einstein"
    chatbot = create_chatbot(url)

    print("Ask me anything about the content of the URL. Type 'exit' to quit.")
    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break
        response = chatbot.invoke({"question": query})
        print("Bot:", response["answer"])
