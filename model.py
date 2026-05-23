from langchain_community.chat_models import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage

llm = ChatOllama(
    model="gemma3:4b",
    temperature=0.7,
    top_p=0.9,
    repeat_penalty=1.1,
    num_predict=200,
    top_k=40
)

chat_history = []

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    chat_history.append(HumanMessage(content=user_input))

    response = llm.invoke(chat_history)

    print("AI:", response.content)

    chat_history.append(AIMessage(content=response.content))