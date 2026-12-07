import os
from datetime import datetime
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# Load environment variables from .env if present
load_dotenv()

# Verify required keys are available
if not os.getenv("OPENAI_API_KEY") or not os.getenv("SERPER_API_KEY"):
    raise ValueError("Please set both OPENAI_API_KEY and SERPER_API_KEY in your environment.")

# Initialize the search tool (ONLY for the Researcher)
search_tool = SerperDevTool()

# Get today's date to help the Researcher fetch fresh news
today = datetime.now().strftime("%B %d, %Y")

# 1. Define Agents
researcher = Agent(
    role="Senior Tech News Researcher",
    goal=f"Find the top 3 most important technology news stories happening on {today}.",
    backstory=(
        "You are an experienced tech journalist and researcher with a sharp eye for "
        "breaking news in AI, software, hardware, and major tech companies. You rely on "
        "live web searches to gather accurate, up-to-date facts."
    ),
    tools=[search_tool],
    verbose=True
)

writer = Agent(
    role="Tech Newsletter Editor",
    goal="Transform the researched tech stories into a crisp, engaging 5-line newsletter.",
    backstory=(
        "You are a concise tech editor known for distilling complex news into bite-sized, "
        "high-impact daily briefings. You never browse the web yourself; you strictly "
        "craft your newsletter from the verified notes handed to you by the researcher."
    ),
    verbose=True  # No tools assigned
)

# 2. Define Tasks
find_task = Task(
    description=(
        f"Search the web for the top 3 technology news stories from today ({today}). "
        "For each story, gather the core headline, what happened, and why it is significant."
    ),
    expected_output=(
        "A clean, structured list of 3 top tech news stories from today, each with a clear "
        "title, a 2-sentence factual summary, and key takeaways."
    ),
    agent=researcher
)

write_task = Task(
    description=(
        "Using ONLY the 3 tech news stories provided in the context, write a daily tech newsletter. "
        "Do not invent stories or search for new ones. Ensure the output is strictly 5 lines long "
        "following the exact structure specified."
    ),
    expected_output=(
        "Strictly 5 lines formatted exactly as follows (no extra intro or outro text):\n"
        "Tech in 5 lines\n"
        "1. <first story summarized in one crisp line>\n"
        "2. <second story summarized in one crisp line>\n"
        "3. <third story summarized in one crisp line>\n"
        "Why it matters: <one line explaining the overarching impact of today's news>"
    ),
    agent=writer,
    context=[find_task]  # Hands the Researcher's output to the Writer
)

# 3. Assemble and Run the Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[find_task, write_task],
    process=Process.sequential,
    verbose=True
)

if __name__ == "__main__":
    result = crew.kickoff()
    print("\n================ FINAL NEWSLETTER ================\n")
    print(result)