from crewai import Agent, Task, Crew, LLM
from crewai.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

# 1. Define the FREE Search Tool for your Agent
@tool("DuckDuckGoSearch")
def search_tool(query: str):
    """Search the web for real-time information on a specific topic."""
    return DuckDuckGoSearchRun().run(query)

# 2. Setup the Local Brain (Llama 3.2)
local_brain = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434"
)

# 3. Define the ACI Agents
researcher = Agent(
    role='Business Intelligence Scout',
    goal='Find 3 current news items from 2026 about {company} in the UAE.',
    backstory='You are a high-speed digital scout. You provide raw facts from the live web.',
    tools=[search_tool],
    llm=local_brain,
    verbose=True
)

strategist = Agent(
    role='Revenue Architect',
    goal='Create a 3-step automation plan for {company} based on current research.',
    backstory='You translate news into business strategy and ROI.',
    llm=local_brain,
    verbose=True
)

# 4. Define the Tasks
task_research = Task(
    description='Perform a live web search for {company}. Identify 3 major shifts or news.',
    expected_output='A summary of 3 key news points.',
    agent=researcher
)

task_strategy = Task(
    description='Based on the research, suggest one AI Agent solution for {company}.',
    expected_output='A 3-step execution plan.',
    agent=strategist,
    context=[task_research]
)

# 5. Form the Crew
al_munaffidh = Crew(
    agents=[researcher, strategist],
    tasks=[task_research, task_strategy]
)

print("\n--- INITIATING AL-MUNAFFIDH: LOCAL ACI ENGINE ---")
result = al_munaffidh.kickoff(inputs={'company': 'Emaar Properties'})
print("\n--- FINAL STRATEGY ---\n")
print(result)