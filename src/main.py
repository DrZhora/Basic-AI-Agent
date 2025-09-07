from langchain.memory import ConversationBufferMemory
from langchain_community.chat_models import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from dotenv import load_dotenv
from utils.tools import get_custom_tools

# Load environment variables
load_dotenv()

def main():
    # Initialize the OpenAI model
    llm = ChatOpenAI(
        temperature=0,
        model_name="gpt-3.5-turbo"
    )
    
    # Initialize memory
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )
    
    # Get tools
    tools = get_custom_tools()
    
    # Initialize the agent
    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
        memory=memory,
        verbose=True
    )
    
    # Main interaction loop
    print("Hello! I'm your AI assistant. I can help you answer questions using search and maintain our conversation context.")
    print("Type 'quit' to exit.")
    
    while True:
        user_input = input("\nYour question: ").strip()
        
        if user_input.lower() == 'quit':
            print("Goodbye!")
            break
        
        try:
            response = agent.run(input=user_input)
            print("\nAssistant:", response)
        except Exception as e:
            print("\nError:", str(e))

if __name__ == "__main__":
    main()
