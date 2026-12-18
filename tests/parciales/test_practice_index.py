from servicio.practice import PracticeIndex


def test_contrato_recuperacion():
    documents = PracticeIndex().similarity_search("¿Qué exige la firma?")
    assert documents
    assert all(isinstance(doc.page_content, str) and isinstance(doc.metadata["source"], str) for doc in documents)


def test_variant_and_out_of_scope():
    assert PracticeIndex().similarity_search("¿Qué ocurre con la liberación?")
    assert PracticeIndex().similarity_search("¿Cuál es la receta de cocina?") == []


def test_quantitative_questions_require_review():
    assert PracticeIndex().similarity_search("¿Cuántos pagos ejecutó el agente?") == []


def test_rejection_noun_retrieves_pending_rule():
    assert any(doc.metadata["source"] == "03_pendientes.txt" for doc in PracticeIndex().similarity_search("¿Está definido el rechazo?"))
