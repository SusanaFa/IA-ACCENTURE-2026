from src.exam_classic_trial import run_trial


def test_trial_uses_fictitious_cases_and_separate_sessions(monkeypatch):
    calls = []

    def simulated_ask(agent, session, message):
        calls.append((session, message))
        return {"intermediate_steps": [], "output": "Respuesta simulada"}

    monkeypatch.setattr("src.exam_classic_trial.ask_classic_agent", simulated_ask)
    records = run_trial(object())
    assert [record["case"] for record in records] == ["period", "rule", "memory_1", "memory_2", "isolation"]
    assert [session for session, _ in calls] == ["a", "b", "c", "c", "d"]
    assert all(record["final_answer"] == "Respuesta simulada" for record in records)
