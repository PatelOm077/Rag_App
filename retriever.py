#Now lets build the retreiver
from config import ChatPromptTemplate,ChatAnthropic,ChatDeepSeek,ChatOpenAI,Chroma,StrOutputParser
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a helpful assistant for Northwind Robotics employees. "
     "Answer ONLY using the context below. "
     "If the answer is not in the context, say you don't know.\n\n{context}"),
    ("human", "{query}"),
])


deepseek_llm  = ChatDeepSeek(model="deepseek-v4-pro",    temperature=0.2)
openai_llm    = ChatOpenAI(model="gpt-5.5",              temperature=0.2)
anthropic_llm = ChatAnthropic(model="claude-sonnet-4-6", temperature=0.2)

MODELS = {"easy": deepseek_llm, "medium": anthropic_llm, "hard": openai_llm}

# Routing thresholds (distance: lower = more confident match)
EASY_CUTOFF   = 1.2
MEDIUM_CUTOFF = 1.6


def score_to_tier(score: float) -> str:
    if score < EASY_CUTOFF:
        return "easy"
    elif score < MEDIUM_CUTOFF:
        return "medium"
    else:
        return "hard"


# --- The RAG call ---
def rag_generate(query: str, store: Chroma, k: int = 3) -> dict:
    results = store.similarity_search_with_score(query, k=k)
    signal  = min(s for _, s in results)
    tier    = score_to_tier(signal)
    context = "\n".join(doc.page_content for doc, _ in results)

    chain  = prompt | MODELS[tier] | StrOutputParser()
    answer = chain.invoke({"context": context, "query": query})
    return {"answer": answer, "tier": tier, "best_score": signal}

