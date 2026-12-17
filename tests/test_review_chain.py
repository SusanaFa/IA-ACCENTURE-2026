from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

from src.review_chain import build_review_chain


def test_review_chain_connects_three_steps():
    # Registra los prompts recibidos por el modelo simulado.
    received_prompts = []

    simulated_responses = [
        "case_11: hallazgo simulado con reserva.",
        "case_11: propuesta simulada pendiente de revisión.",
        "Resumen final simulado.",
    ]

    def simulate_model(prompt):
        received_prompts.append(prompt.to_string())
        response_index = len(received_prompts) - 1

        return AIMessage(
            content=simulated_responses[response_index]
        )

    model = RunnableLambda(simulate_model)
    chain = build_review_chain(model)

    result = chain.invoke(
        {"review_text": "Documento de revisión usado en la prueba."}
    )

    # Verifica las tres llamadas y la transmisión entre etapas.
    assert len(received_prompts) == 3
    assert (
        "Documento de revisión usado en la prueba."
        in received_prompts[0]
    )
    assert simulated_responses[0] in received_prompts[1]
    assert simulated_responses[1] in received_prompts[2]

    # Verifica el contenido final y su normalización a str.
    assert result == simulated_responses[2]
    assert type(result) is str