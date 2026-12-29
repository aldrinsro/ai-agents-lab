from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os 

load_dotenv()

llm = ChatOpenAI(
        model=os.getenv("KIMI_MODEL", "kimi-k3.1-pro"),
        api_key=os.getenv("MOONSHOT_API_KEY"),
        base_url=os.getenv("MOONSHOT_BASE_URL", "https://api.moonshot.ai/v1"),
)

search= DuckDuckGoSearchRun()

prompt = ChatPromptTemplate.from_template(
    """
    You are helpful AI assistant.You must answer the user's question
    based *only* on the following search results.If  the search results
    are emplty or do not contain the answer , say ' I could not find any 
    information on that.'
    
    Search Results:
    {context}

    Question:
    {question}
    """
)

chain = (
    RunnablePassthrough.assign(
        context=lambda x: search.run(x["question"])
    )
    |prompt
    |llm
)

print("🤖 Hello! I'm a real-time AI assistant. What's new?")
while True:
    try:
        user_query = input("You: ")
        if user_query.lower() in ["exit", "quit"]:
            print("🤖 Goodbye!")
            break
        
        print("🤖 Thinking...")
        
        # This one line runs the whole RAG process
        response = chain.invoke({"question": user_query})
        
        print(f"🤖: {response.content}")

    except Exception as e:
        print(f"An error occurred: {e}")