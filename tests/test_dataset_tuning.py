from google.genai import types

from src.dataset_tuning import build_examples, count_topics, validate_examples


def test_dataset_has_multiple_balanced_categories_and_no_issues():
    examples = build_examples()
    assert len(examples) >= 10
    assert validate_examples(examples) == []
    assert count_topics(examples) == {"signature": 4, "monthly_assignment": 4, "rejected_exam": 4, "other": 4}


def test_validator_detects_invalid_json_missing_keys_and_duplicates():
    examples = [
        types.TuningExample(text_input="Consulta", output='{"topic": "signature"}'),
        types.TuningExample(text_input=" consulta ", output="{'topic': 'signature'}"),
        types.TuningExample(text_input="Otra", output="{}"),
        types.TuningExample(text_input="Una más", output='{"topic": []}'),
    ]
    issues = validate_examples(examples)
    assert any("duplicada" in issue for issue in issues)
    assert any("JSON inválida" in issue for issue in issues)
    assert any("esquema" in issue for issue in issues)
    assert sum("esquema" in issue for issue in issues) == 2
