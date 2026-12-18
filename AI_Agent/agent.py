from google.adk.agents.llm_agent import Agent
# here it is the root agent 
# the details provided here are used for the models answers 
root_agent = Agent(
    model='gemini-2.5-flash', # model name
    name='root_agent', 
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
