from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda
import pytest
from src.support_router import (
    build_classification_chain,
    build_support_response_chains,
    build_support_router,
)

def test_classification_passes_message_and_normalizes_output():
    received_prompts = []

    def simulate_model(prompt):
        # Registra el prompt y devuelve una etiqueta con formato irregular.
        received_prompts.append(prompt.to_string())
        return AIMessage(content=" Question\n")

    model = RunnableLambda(simulate_model)
    chain = build_classification_chain(model)

    result = chain.invoke(
        {"message": "¿Cómo puedo cambiar mi contraseña?"}
    )

    assert len(received_prompts) == 1
    assert (
        "¿Cómo puedo cambiar mi contraseña?"
        in received_prompts[0]
    )
    assert result == "question"

@pytest.mark.parametrize(
    "category, expected_route",
    [
        ("question", "question"),
        ("complaint", "complaint"),
        ("suggestion", "suggestion"),
        ("unknown", "fallback"),
        ("unexpected_label", "fallback"),
    ],
)
def test_router_executes_only_selected_route(category, expected_route):
    executed_routes = []
    message = "Mensaje ficticio para comprobar el enrutamiento."

    def simulate_classification(data):
        return category

    def make_route(route_name):
        def run_route(data):
            # Registra la ruta ejecutada y los datos recibidos.
            executed_routes.append((route_name, dict(data)))
            return f"Respuesta de {route_name}"

        return RunnableLambda(run_route)

    router = build_support_router(
        RunnableLambda(simulate_classification),
        question_chain=make_route("question"),
        complaint_chain=make_route("complaint"),
        suggestion_chain=make_route("suggestion"),
        fallback_chain=make_route("fallback"),
    )

    result = router.invoke({"message": message})

    assert result == f"Respuesta de {expected_route}"
    assert executed_routes == [
        (
            expected_route,
            {"message": message, "category": category},
        )
    ]

def test_support_flow_classifies_then_answers_with_context():
    received_prompts = []
    simulated_responses = [
        " Question\n",
        "Respuesta simulada basada en el contexto.",
    ]

    def simulate_model(prompt):
        received_prompts.append(prompt.to_string())
        index = len(received_prompts) - 1
        return AIMessage(content=simulated_responses[index])

    model = RunnableLambda(simulate_model)
    routes = build_support_response_chains(model)

    router = build_support_router(
        build_classification_chain(model),
        question_chain=routes["question"],
        complaint_chain=routes["complaint"],
        suggestion_chain=routes["suggestion"],
        fallback_chain=routes["fallback"],
    )

    message = "¿Dónde encuentro la guía de prueba?"
    context = "Contexto ficticio: la guía está en la sección Ayuda."

    result = router.invoke({
        "message": message,
        "context": context,
    })

    # Una llamada clasifica y otra redacta en la ruta elegida.
    assert len(received_prompts) == 2
    assert message in received_prompts[0]
    assert message in received_prompts[1]
    assert context in received_prompts[1]
    assert (
        "Responde la consulta usando el contexto disponible."
        in received_prompts[1]
    )
    assert result == simulated_responses[1]


@pytest.mark.parametrize("category", ["unknown", "unexpected_label"])
def test_support_flow_uses_fallback_without_second_model_call(category):
    received_prompts = []

    def simulate_model(prompt):
        received_prompts.append(prompt.to_string())

        # Una segunda consulta indicaría que el respaldo usó el modelo.
        if len(received_prompts) > 1:
            pytest.fail("El respaldo no debe consultar al modelo.")

        return AIMessage(content=category)

    model = RunnableLambda(simulate_model)
    routes = build_support_response_chains(model)

    router = build_support_router(
        build_classification_chain(model),
        question_chain=routes["question"],
        complaint_chain=routes["complaint"],
        suggestion_chain=routes["suggestion"],
        fallback_chain=routes["fallback"],
    )

    result = router.invoke({
        "message": "Mensaje ambiguo de prueba.",
        "context": "Contexto ficticio.",
    })

    assert len(received_prompts) == 1
    assert result == (
        "¿Podrías aclarar si necesitas ayuda con una consulta, "
        "reportar un problema o proponer una mejora?"
    )
