#Now lets do the Vectorstore and the data thing
from config import Chroma,CHROMA_DIR,Embeddings
from loader import load_all_documents
from chunker import chunk_texts

def build_vectorstore()->Chroma:
    store = Chroma(persist_directory=CHROMA_DIR,embedding_function=Embeddings)
    if store._collection.count() > 0:
        print(f" Loading existing store {store._collection.count()} vectors")
        return store
    texts = load_all_documents("./data")
    chunks = chunk_texts(texts)
    return Chroma.from_texts(texts=chunks,embedding=Embeddings,persist_directory=CHROMA_DIR)

vectorstore = build_vectorstore()
    

    