from servicio.practice import PracticeModel
from src.rag_prompt import build_context, build_rag_prompt
from langchain_core.documents import Document


def test_contrato_modelo(reviewed_prompt):
    context = build_context([Document(page_content="Regla de prueba.", metadata={"source": "demo.txt"})])
    prompt = build_rag_prompt(reviewed_prompt).invoke({"question": "Consulta", "context": context})
    result = PracticeModel().invoke(prompt)
    assert isinstance(result.text, str)
    assert "Regla de prueba." in result.text and "demo.txt" in result.text


def test_no_invented_source_without_context():
    class EmptyPrompt:
        def to_string(self):
            return "Sin contexto"
    assert "No hay fuente" in PracticeModel().invoke(EmptyPrompt()).text


def test_model_preserves_first_retrieved_source(reviewed_prompt):
    documents = [Document(page_content="Primera regla.", metadata={"source": "a.txt"}),
                 Document(page_content="Segunda regla.", metadata={"source": "b.txt"})]
    prompt = build_rag_prompt(reviewed_prompt).invoke({"question": "Consulta", "context": build_context(documents)})
    answer = PracticeModel().invoke(prompt).text
    assert "Primera regla." in answer and "[a.txt]" in answer
    assert "[b.txt]" not in answer
