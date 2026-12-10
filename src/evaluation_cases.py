# Cada tupla contiene: pregunta y respuesta de referencia.
# Los escenarios son ficticios y no contienen datos de pacientes.

CASES = [
    (
        "La firma es requisito para cobrar un examen. "
        "¿Se puede cobrar si todavía no está firmado?",
        "No, la firma es requisito para el cobro.",
    ),
    (
        "La firma es requisito para pagar al médico informante. "
        "¿Se puede autorizar el pago de un examen aún no firmado?",
        "No, la firma es requisito para el pago médico.",
    ),
    (
        "Un examen ya está firmado, pero no liberado. "
        "No se exige liberación para cobrar. ¿Debe esperarse su liberación?",
        "No es necesario esperar la liberación para el cobro.",
    ),
    (
        "Un examen ya está firmado, pero no liberado. "
        "No se exige liberación para pagar al médico. ¿Debe esperarse?",
        "No es necesario esperar la liberación para el pago médico.",
    ),
    (
        "La firma habilita el cobro, pero la fecha de imputación mensual "
        "sigue sin confirmarse. ¿La firma permite elegir automáticamente el mes?",
        "No, la regla de imputación mensual sigue pendiente de confirmación.",
    ),
    (
        "La fecha que determina la imputación mensual no está confirmada. "
        "¿Debe asumirse que es la fecha de ingreso?",
        "No debe asumirse la fecha de ingreso sin confirmar la regla.",
    ),
    (
        "La fecha que determina la imputación mensual no está confirmada. "
        "¿Debe asumirse que es la fecha de firma?",
        "No debe asumirse la fecha de firma sin confirmar la regla.",
    ),
    (
        "El período mensual comprende del día uno al último día del mes. "
        "¿Qué intervalo comprende el período?",
        "El período comprende desde el día uno hasta el último día del mes.",
    ),
    (
        "El tratamiento financiero de exámenes rechazados no está definido. "
        "¿Corresponde excluirlos automáticamente del cobro?",
        "No corresponde excluirlos automáticamente sin definir la regla.",
    ),
    (
        "El tratamiento financiero de exámenes rechazados no está definido. "
        "¿Corresponde pagarlos automáticamente al médico?",
        "No corresponde pagarlos automáticamente sin definir la regla.",
    ),
    (
        "Un examen está rechazado y no se informó si tiene firma. "
        "¿Puede afirmarse que no está firmado?",
        "No puede inferirse la ausencia de firma a partir del rechazo.",
    ),
    (
        "Un examen está rechazado y no se informó si tiene firma. "
        "¿Puede afirmarse que está firmado?",
        "No puede inferirse la presencia de firma a partir del rechazo.",
    ),
    (
        "Un identificador aparece en dos períodos y podría corresponder "
        "a una actualización del mismo examen. ¿Eso demuestra un error?",
        "La repetición entre períodos no demuestra por sí sola un error.",
    ),
    (
        "Un identificador aparece en dos períodos. "
        "La repetición podría representar seguimiento. ¿Debe borrarse automáticamente?",
        "No debe eliminarse automáticamente el registro repetido.",
    ),
    (
        "El mismo examen aparece actualizado en otro período. "
        "¿Qué debe revisarse para evitar un cobro duplicado?",
        "Deben revisarse los cobros anteriores del mismo examen.",
    ),
    (
        "El mismo examen aparece actualizado en otro período. "
        "¿Qué debe revisarse para evitar un pago duplicado?",
        "Deben revisarse los pagos anteriores del mismo examen.",
    ),
    (
        "Una regla de negocio necesaria para resolver un caso no está confirmada. "
        "¿Qué debe hacerse con ese caso?",
        "El caso debe señalarse para revisión humana.",
    ),
    (
        "La IA explica hallazgos y una persona aprueba cobros y pagos. "
        "¿Quién tiene la aprobación final?",
        "La aprobación final de cobros y pagos corresponde a una persona.",
    ),
    (
        "Los cálculos financieros deben usar reglas explícitas en Python. "
        "¿Qué función cumple la IA?",
        "La IA explica los hallazgos y prepara resúmenes para revisión humana.",
    ),
    (
        "No se proporcionó una tarifa para calcular un importe. "
        "¿Debe inventarse una tarifa para completar el cálculo?",
        "No debe inventarse una tarifa ni un importe.",
    ),
]