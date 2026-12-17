import pytest
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.language_models.fake_chat_models import FakeMessagesListChatModel

from src.exam_agent import ask_exam_agent, build_exam_agent
from src.exam_tools import get_monthly_period
from src.exam_agent_demo import demo_traces, run_demo


class ToolModel(FakeMessagesListChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


def test_monthly_period_and_invalid_input():
    assert get_monthly_period.invoke({"year": 2024, "month": 2}) == "2024-02-01 a 2024-02-29"
    with pytest.raises(ValueError):
        get_monthly_period.invoke({"year": 2024, "month": 13})


def test_agent_calls_tool_and_keeps_observable_messages():
    model = ToolModel(responses=[
        AIMessage(content="", tool_calls=[{"name": "get_exam_rule", "args": {"topic": "monthly_assignment"}, "id": "call-1"}]),
        AIMessage(content="La imputación requiere revisión humana."),
    ])
    result = ask_exam_agent(build_exam_agent(model), "test", "¿Cómo se imputa?")
    tool_results = [m for m in result["messages"] if isinstance(m, ToolMessage)]
    assert len(tool_results) == 1
    assert "pendiente" in tool_results[0].content
    assert result["messages"][-1].content == "La imputación requiere revisión humana."


def test_sessions_keep_history_separate():
    model = ToolModel(responses=[AIMessage(content="Uno"), AIMessage(content="Dos"), AIMessage(content="Tres")])
    agent = build_exam_agent(model)
    ask_exam_agent(agent, "a", "Primero")
    second = ask_exam_agent(agent, "a", "Segundo")
    other = ask_exam_agent(agent, "b", "Otra sesión")
    assert [m.content for m in second["messages"] if isinstance(m, HumanMessage)] == ["Primero", "Segundo"]
    assert [m.content for m in other["messages"] if isinstance(m, HumanMessage)] == ["Otra sesión"]


def test_demo_observes_both_tools_and_retains_first_turn():
    messages = run_demo()
    results = [message for message in messages if isinstance(message, ToolMessage)]
    assert [message.name for message in results] == ["get_monthly_period", "get_exam_rule"]
    assert "2024-02-29" in results[0].content
    assert "pendiente" in results[1].content
    assert len([message for message in messages if isinstance(message, HumanMessage)]) == 2
    traces = demo_traces(messages)
    assert [trace["actions"][0]["tool"] for trace in traces] == ["get_monthly_period", "get_exam_rule"]
    assert traces[0]["actions"][0]["arguments"] == {"year": 2024, "month": 2}
    assert "2024-02-29" in traces[0]["actions"][0]["observation"]
