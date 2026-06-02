# Lets go the mall everybody - Robin Scherbatsky
import os
import json
import csv
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI
from langchain_deepseek import ChatDeepSeek
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# Now lets load up the env files
Deepseek_API_KEY  = os.getenv("DEEPSEEK_API_KEY")
OpenAI_API_KEY   = os.getenv("OPENAI_API_KEY")
Anthropic_API_KEY = os.getenv("ANTHROPIC_API_KEY")
CHROMA_DIR = "./chroma_db"

# The models 
deepseek = ChatDeepSeek(model="deepseek-v4-pro",temperature=1)
openai = ChatOpenAI(model="gpt-5.5", temperature=1)
anthropic = ChatAnthropic(model="claude-sonnet-4-6",temperature=1)

#The Embeddings from the HuggingFace are Following
Embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")