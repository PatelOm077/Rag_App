# But um and Lets go the mall
# In this we will do the Semantic chunking which you know does the vector thing 
from config import SemanticChunker,Embeddings
def chunk_texts(texts:list[str])-> list[str]:
    Splitter = SemanticChunker(embeddings=Embeddings,breakpoint_threshold_type="percentile")
    chunks=[]
    for text in texts:
        chunks.extend(Splitter.split_text(text))
    return chunks