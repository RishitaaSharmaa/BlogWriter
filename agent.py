from crewai import Agent
from tools import yt_tool
from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
load_dotenv()
api_key=os.getenv("GROQ_API")
llm=ChatGroq(api_key=api_key,model_name="whisper-large-v3")

blog_researcher=Agent(
    role='Blog Researcher from Youtube Videos',
    goal='get the relevant video transcription for this topic {topic} from the provided youtube channel',
    verbose=True,
    memory=True,
    backstory=(
        "Expert in understanding videos in AI ,Data Science , Machine Learning and GEN AI and providing suggestions"
    ),
    tools=[yt_tool],
    allow_delegation=True,
    llm=llm
)

blog_writer=Agent(
    role='Blog Writer',
    goal='Narrate compelling tech stories about the video {topic} from Youtube Video',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate adn educate,bringing new"
        "discoveries to light in an accessible manner."
    ),
    tools=[yt_tool],
    allow_delegation=False,
    llm=llm
)
