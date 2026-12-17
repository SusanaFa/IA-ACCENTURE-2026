import pytest
from langchain_core.messages import AIMessage
from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel

from src.exam_classic_agent import ask_classic_agent, build_classic_agent


class ToolModel(FakeMessagesListChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


@pytest.mark.parametrize("tool,args,expected", [
    ("get_exam_rule", {"topic": "monthly_assignment"}, "pendiente"),
    ("get_monthly_period", {"year": 2024, "month": 2}, "2024-02-29"),
])
def test_classic_agent_executes_each_tool_and_returns_intermediate_step(tool, args, expected):
    model = ToolModel(responses=[
        AIMessage(content="", tool_calls=[{"name": tool, "args": args, "id": "call-1"}]),
        AIMessage(content="Respuesta ficticia."),
    ])
    result = ask_classic_agent(build_classic_agent(model), "demo", "Pregunta ficticia")
    action, observation = result["intermediate_steps"][0]
    assert action.tool == tool
    assert expected in observation
    assert result["output"] == "Respuesta ficticia."


def test_classic_memory_keeps_sessions_separate():
    model = ToolModel(responses=[AIMessage(content="Uno"), AIMessage(content="Dos"), AIMessage(content="Tres")])
    agent = build_classic_agent(model)
    ask_classic_agent(agent, "a", "Primero")
    ask_classic_agent(agent, "a", "Segundo")
    ask_classic_agent(agent, "b", "Otra sesión")
    assert [m.content for m in agent.get_session_history("a").messages] == ["Primero", "Uno", "Segundo", "Dos"]
    assert [m.content for m in agent.get_session_history("b").messages] == ["Otra sesión", "Tres"]


def test_classic_direct_answer_has_no_tool_steps():
    agent = build_classic_agent(ToolModel(responses=[AIMessage(content="Hola")]))
    assert ask_classic_agent(agent, "a", "Hola")["intermediate_steps"] == []


def test_structured_text_output_is_preserved_as_memory_for_next_turn():
    model = ToolModel(responses=[
        AIMessage(content=[{"type": "text", "text": "Centro Azul", "index": 0}]),
        AIMessage(content="Centro Azul"),
    ])
    agent = build_classic_agent(model)
    first = ask_classic_agent(agent, "a", "Recuerda Centro Azul")
    second = ask_classic_agent(agent, "a", "¿Cuál centro?")
    assert first["output"] == "Centro Azul"
    assert second["output"] == "Centro Azul"
    assert [m.content for m in agent.get_session_history("a").messages] == [
        "Recuerda Centro Azul", "Centro Azul", "¿Cuál centro?", "Centro Azul"
    ]
