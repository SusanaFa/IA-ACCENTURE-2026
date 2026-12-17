from langchain_core.runnables import RunnableLambda
from langchain_google_genai.chat_models import (
    GoogleConnectionError,
    GoogleRateLimitError,
    GoogleTimeoutError,
)


def build_resilient_chain(primary_chain):
    # Ofrece una respuesta fija ante los fallos técnicos contemplados.
    error_fallback = RunnableLambda(
        lambda data: (
            "No fue posible generar una respuesta en este momento. "
            "Puedes volver a intentarlo más tarde."
        )
    )

    return primary_chain.with_fallbacks(
        [error_fallback],
        exceptions_to_handle=(
            ConnectionError,
            TimeoutError,
            GoogleConnectionError,
            GoogleTimeoutError,
            GoogleRateLimitError,
        ),
    )