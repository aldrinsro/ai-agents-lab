import os 
from typing import TypedDict ,List 
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END 
from langchain_community.tools.ddg_search import DuckDuckGoSearchRun
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate 

load_dotenv()

class AgentState(TypedDict):
    topic:str
    research_data:List[str]
    blog_post : str 

def research_node(state:AgentState) : 
    topic = state["topic"]
    print(f"Researcher is looking up:{topic}....")

    search=DuckDuckGoSearchRun()

    try:
        results =search.run(f"key facts and lastest news about{topic}")
    except Exception as e : 
        results = f"Could not find data : {e}"

    print("Research complete.")

    return {"research_data":state.get("research_data",[])+[results]}

def writer_node(state:AgentState) : 
    print(" Writer is drafting the post...")

    topic = state["topic"]
    data = state["research_data"][-1] if state["research_data"] else ""

    llm =ChatOpenAI(
        model=os.getenv("KIMI_MODEL", "kimi-k3.1-pro"),
        api_key=os.getenv("MOONSHOT_API_KEY"),
        base_url=os.getenv("MOONSHOT_BASE_URL", "https://api.moonshot.ai/v1"),
    )

    prompt = ChatPromptTemplate.from_template(
    """
    You are a tech blog writer.
    Write a short , engaging blog post about "{topic}"
    based ONLY on the following research data : 

    {data}

    return just the blog post content."""
    )
    chain= prompt|llm 
    response = chain.invoke({"topic":topic,"data":data})

    print("Writing complete")
    return {"blog_post":response.content}

#---- Build the Langgraph -----

workflow = StateGraph(AgentState)

workflow.add_node("Researcher", research_node)
workflow.add_node("Writer",writer_node)

#FLow : Start -> Researcher-Z-> Writer-> END 

workflow.set_entry_point("Researcher")
workflow.add_edge("Researcher","Writer")
workflow.add_edge("Writer",END)


app = workflow.compile()

if __name__ == "__main__":
    print("Starting the Multi-Agent System... \n")

    inputs : AgentState={
        "topic":"The Future of AI Agents",
        "research_data":[],
        "blog_post":"",
    }

    result=app.invoke(inputs)

    print("\n---------------- FINAL OUTPUT ----------------\n")
    print(result["blog_post"])