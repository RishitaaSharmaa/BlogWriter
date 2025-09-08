from crewai_tools import YoutubeChannelSearchTool
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
load_dotenv()

api_key=os.getenv("GROQ_API")  
llm=ChatGroq(api_key=api_key,model_name="whisper-large-v3")

from langchain_huggingface import HuggingFaceEmbeddings
embeddings=HuggingFaceEmbeddings(model='all-MiniLM-L12-v2')

yt_tool = YoutubeChannelSearchTool(
    youtube_channel_handle='@krishnaik06',
    config=dict(
        llm=llm,
        embedder=embeddings,
    )
)
