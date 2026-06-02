import gradio as gr
from retriever import rag_generate
from vectorstore import vectorstore

def chat(message, history):
    out = rag_generate(message, vectorstore)
    tag = f"\n\n_(routed to **{out['tier']}** · score {out['best_score']:.3f})_"
    return out["answer"] + tag

demo = gr.ChatInterface(
    fn=chat,
    title="Northwind Robotics Assistant",
    description="Ask anything about Northwind Robotics. Powered by RAG with automatic model routing.",
)

if __name__ == "__main__":
    demo.launch(inbrowser=True)
