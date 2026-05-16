from langchain_classic.chains import ConversationChain
from langchain_classic.memory import ConversationBufferMemory
from langchain_google_genai import ChatGoogleGenerativeAI

# LLM
llm = ChatGoogleGenerativeAI(
model="gemini-2.5-flash-lite",
google_api_key="AIzaSyAINjt69NkPU7zYJwcMnt4kly_xuI7dj4Y ",
temperature=0.5
)
# Memory
memory = ConversationBufferMemory()

# Conversation Chain
conversation = ConversationChain(
llm=llm,
memory=memory,
verbose=True
)

# Chat Loop
while True:
      user_input = input("You: ")
      if user_input.lower() == "exit":
             break
      response = conversation.predict(
      input=user_input
)
print("AI:", response)