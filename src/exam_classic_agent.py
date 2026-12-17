"""Agente con la interfaz clásica indicada en el curso."""

from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableLambda
from langchain_core.runnables.history import RunnableWithMessageHistory

from src.exam_tools import get_exam_rule, get_monthly_period


def build_classic_agent(model):
    """Crea el agente y su memoria temporal, con modelo inyectado."""
    tools = [get_exam_rule, get_monthly_period]
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Eres Examia. Usa las herramientas para consultar reglas y períodos. "
         "No inventes reglas, no autorices pagos ni cobros y señala las reglas "
         "pendientes para revisión humana. No afirmes realizar acciones reales."),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder("agent_scratchpad"),
    ])
    executor = AgentExecutor(
        agent=create_tool_calling_agent(model, tools, prompt),
        tools=tools,
        return_intermediate_steps=True,
        max_iterations=10,
    )
    histories = {}

    def get_history(session_id):
        # Cada instancia guarda sus propias sesiones solo en memoria.
        if session_id not in histories:
            histories[session_id] = InMemoryChatMessageHistory()
        return histories[session_id]

    def normalize_output(result):
        # La memoria requiere texto, aunque el proveedor devuelva bloques.
        output = result["output"]
        if isinstance(output, list):
            output = AIMessage(content=output).text
        if not isinstance(output, str):
            raise ValueError("La respuesta del agente no contiene texto válido")
        return {**result, "output": output}

    return RunnableWithMessageHistory(
        executor | RunnableLambda(normalize_output),
        get_history,
        input_messages_key="input",
        output_messages_key="output",
        history_messages_key="chat_history",
    )


def ask_classic_agent(agent, session_id: str, message: str):
    """Devuelve la respuesta y los pasos intermedios de una interacción."""
    if not session_id.strip() or not message.strip():
        raise ValueError("La sesión y el mensaje no pueden estar vacíos")
    return agent.invoke({"input": message}, config={"configurable": {"session_id": session_id}})
