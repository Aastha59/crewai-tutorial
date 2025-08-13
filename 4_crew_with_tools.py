# from dotenv import load_dotenv
# load_dotenv()
# import os
# # Verify keys are loaded
# print("GEMINI_KEY:", os.getenv("GEMINI_API_KEY"))
# print("SERPER_KEY:", os.getenv("SERPER_API_KEY"))
#
# from crewai import LLM
#
# llm = LLM(
#     model="gemini/gemini-2.0-flash",
#     temperature=0.1
# )
#
# from crewai import Agent, Task, Crew
# # GIVE CURRENT FACTS FROM GOOGLE
# from crewai_tools import SerperDevTool
# search_tool = SerperDevTool(serper_api_key="d4e336ac0bdec9d51c181d78ecee2b2573d6fcf3f1baadd8535e19c560ae4140")
# research_agent = Agent(
#     role="Research Specialist",
#     goal="Research interesting facts about the topic: {topic}",
#     backstory="You are an expert at finding relevant and factual data.",
#     tools=[SerperDevTool()],
#     verbose=True,
#     llm=llm
# )
#
# writer_agent = Agent(
#     role="Creative Writer",
#     goal="Write a short blog summary using the research",
#     backstory="You are skilled at writing engaging summaries based on provided content",
#     llm=llm,
#     verbose=True
# )
#
# task1 = Task(
#     description="Find 3-5 interesting and recent facts about {topic}.",
#     expected_output="A bullet list of 3-5 facts.",
#     agent=research_agent
# )
#
# task2 = Task(
#     description="Write a 100-word blog post summary about {topic} using the facts from the research.",
#     expected_output="A blog post summary",
#     agent=writer_agent,
#     context=[task1]
# )
#
# crew = Crew(
#    agents=[research_agent, writer_agent],
#    tasks=[task1, task2],
#    verbose=True
# )
#
# crew.kickoff(inputs={"topic": "The future of electrical vehicles"})
#