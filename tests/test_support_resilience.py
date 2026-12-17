import pytest
from langchain_core.runnables import RunnableLambda

from src.support_resilience import build_resilient_chain

from langchain_core.messages import AIMessage
from langchain_google_genai.chat_models import (
    GoogleAuthenticationError,
    GoogleConnectionError,
    GoogleInvalidRequestError,
    GooglePermissionDeniedError,
    GoogleRateLimitError,
    GoogleTimeoutError,
)

from src.support_router import (
    build_classification_chain,
    build_support_response_chains,
    build_support_router,
)

def test_resilient_chain_preserves_successful_response():
    received_inputs = []

    def respond(data):
        received_inputs.append(data)
        return "Respuesta de la cadena principal."

    chain = build_resilient_chain(RunnableLambda(respond))
    input_data = {"message": "Consulta ficticia."}

    result = chain.invoke(input_data)

    assert result == "Respuesta de la cadena principal."
    assert received_inputs == [input_data]


@pytest.mark.parametrize("error_type", [ConnectionError, TimeoutError])
def test_resilient_chain_returns_fallback_without_retry(error_type):
    received_inputs = []

    def fail(data):
        received_inputs.append(data)
        raise error_type("Fallo técnico simulado.")

    chain = build_resilient_chain(RunnableLambda(fail))
    input_data = {"message": "Consulta ficticia."}

    result = chain.invoke(input_data)

    assert result == (
        "No fue posible generar una respuesta en este momento. "
        "Puedes volver a intentarlo más tarde."
    )

    # Una sola ejecución: el respaldo no reintenta la cadena principal.
    assert received_inputs == [input_data]


def test_resilient_chain_propagates_unhandled_error():
    def reject_input(data):
        raise ValueError("Entrada inválida simulada.")

    chain = build_resilient_chain(RunnableLambda(reject_input))

    # Este error no está incluido en exceptions_to_handle.
    with pytest.raises(ValueError, match="Entrada inválida simulada"):
        chain.invoke({"message": "Consulta ficticia."})


@pytest.mark.parametrize("failure_stage", ["classification", "response"])
def test_resilient_router_handles_failure_at_either_stage(failure_stage):
    received_prompts = []

    def simulate_model(prompt):
        received_prompts.append(prompt.to_string())

        if failure_stage == "classification":
            raise ConnectionError("Fallo simulado al clasificar.")

        if len(received_prompts) == 1:
            return AIMessage(content="question")

        raise TimeoutError("Fallo simulado al redactar.")

    model = RunnableLambda(simulate_model)
    routes = build_support_response_chains(model)

    router = build_support_router(
        build_classification_chain(model),
        question_chain=routes["question"],
        complaint_chain=routes["complaint"],
        suggestion_chain=routes["suggestion"],
        fallback_chain=routes["fallback"],
    )

    resilient_router = build_resilient_chain(router)

    result = resilient_router.invoke({
        "message": "¿Dónde encuentro la guía?",
        "context": "Contexto ficticio: la guía está en Ayuda.",
    })

    assert result == (
        "No fue posible generar una respuesta en este momento. "
        "Puedes volver a intentarlo más tarde."
    )

    expected_calls = 1 if failure_stage == "classification" else 2
    assert len(received_prompts) == expected_calls

@pytest.mark.parametrize(
    "error_type",
    [
        GoogleConnectionError,
        GoogleTimeoutError,
        GoogleRateLimitError,
    ],
)
def test_resilient_chain_handles_connector_technical_errors(error_type):
    def fail(data):
        raise error_type("Fallo del conector simulado.")

    chain = build_resilient_chain(RunnableLambda(fail))

    result = chain.invoke({"message": "Consulta ficticia."})

    assert result == (
        "No fue posible generar una respuesta en este momento. "
        "Puedes volver a intentarlo más tarde."
    )


@pytest.mark.parametrize(
    "error_type",
    [
        GoogleAuthenticationError,
        GooglePermissionDeniedError,
        GoogleInvalidRequestError,
    ],
)
def test_resilient_chain_propagates_connector_configuration_errors(
    error_type,
):
    error = error_type("Error no recuperable simulado.")

    def fail(data):
        raise error

    chain = build_resilient_chain(RunnableLambda(fail))

    with pytest.raises(error_type) as captured:
        chain.invoke({"message": "Consulta ficticia."})

    # Comprueba que se propaga la misma excepción.
    assert captured.value is error