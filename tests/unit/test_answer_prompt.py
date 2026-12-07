from datasheet_agent.agent import chat


def test_strict_prompt_is_the_default(monkeypatch) -> None:
    monkeypatch.delenv("DATASHEET_STRICT_ANSWER", raising=False)
    assert chat.strict_answer_enabled()
    assert chat.system_prompt() == chat.SYSTEM_PROMPT + chat.STRICT_ANSWER_SUFFIX


def test_strict_prompt_can_be_disabled_for_baseline_replay(monkeypatch) -> None:
    monkeypatch.setenv("DATASHEET_STRICT_ANSWER", "0")
    assert not chat.strict_answer_enabled()
    assert chat.system_prompt() == chat.SYSTEM_PROMPT


def test_strict_prompt_explicit_enable(monkeypatch) -> None:
    monkeypatch.setenv("DATASHEET_STRICT_ANSWER", "1")
    assert chat.strict_answer_enabled()
    assert chat.system_prompt() == chat.SYSTEM_PROMPT + chat.STRICT_ANSWER_SUFFIX
