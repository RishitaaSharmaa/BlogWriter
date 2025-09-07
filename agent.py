from crewai import Agent
from tools import yt_tool
from dotenv import load_dotenv
import os

load_dotenv()

api_key=os.getenv("GROQ_API")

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
    allow_delegation=False
)
