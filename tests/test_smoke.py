from architecture_advisor.guardrails import looks_like_client_material
from architecture_advisor.llm import get_client
from architecture_advisor.modes import DesignSession, ReviewSession


def test_echo_client_offline():
    assert get_client("echo").complete([]) == "[echo] "


def test_design_interview_asks_each_topic():
    s = DesignSession(get_client("echo"))
    assert s.next_question() == "Tell me about the requirements."
    s.answer("requirements", "order API")
    assert "expected load" in s.next_question()


def test_review_runs():
    assert ReviewSession(get_client("echo")).assess("3 services, slow API").startswith("[echo]")


def test_guardrail_flags_pasted_code():
    assert looks_like_client_material("import os\nprint(1)")
    assert looks_like_client_material('resource "aws_s3_bucket" "x" {}')
    assert not looks_like_client_material("Three microservices behind an API gateway; reports are slow.")
