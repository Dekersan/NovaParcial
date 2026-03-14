from langchain_aws import ChatBedrock
from langgraph.prebuilt import create_react_agent  # keep this
from tools import sumar, convertir_mayusculas, contar_palabras

llm = ChatBedrock(
    model_id="us.amazon.nova-2-lite-v1:0",
    region_name="us-west-2",
)

tools = [sumar, convertir_mayusculas, contar_palabras]

agent_executor = create_react_agent(llm, tools)

while True:
    pregunta = input("Pregunta: ")
    respuesta = agent_executor.invoke({"messages": [{"role": "user", "content": pregunta}]})
    print("Respuesta:", respuesta["messages"][-1].content)