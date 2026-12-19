"""Sondas ficticias: la comprobación numérica no prueba respaldo semántico."""

from langchain_core.documents import Document
from langchain_core.messages import AIMessage
from src.grounding_review import unsupported_numbers
from src.rag_pipeline import answer_question


def test_numeric_claims_compared_to_context_without_counting_source_name():
    docs = [Document(page_content="El plazo ficticio es 30 días.", metadata={"source": "02_regla.txt"})]
    assert unsupported_numbers("El plazo es 30 días [02_regla.txt]", docs) == set()
    assert unsupported_numbers("El plazo es 45 días [02_regla.txt]", docs) == {"45"}


def test_unsupported_number_does_not_reach_displayed_answer(reviewed_prompt):
    class Index:
        def similarity_search(self, question, k):
            return [Document(page_content="El plazo ficticio es 30 días.",
                             metadata={"source": "demo.txt", "chunk_id": "demo.txt:0"})]

    class InventingModel:
        def invoke(self, prompt):
            return AIMessage(content="El plazo es 45 días [demo.txt]")

    events = []
    result = answer_question(Index(), InventingModel(), "Consulta ficticia", release_path=reviewed_prompt,
                             event_sink=events.append)
    assert "revisión humana" in result["answer"]
    assert "45" not in result["answer"]
    assert result["model_answer"] is None
    assert any(event.get("reason") == "unsupported_numbers" for event in events)


def test_heuristic_does_not_claim_to_detect_changed_meaning():
    docs = [Document(page_content="El valor es 30 días.", metadata={"source": "regla.txt"})]
    assert unsupported_numbers("El valor es 30 años [regla.txt]", docs) == set()
