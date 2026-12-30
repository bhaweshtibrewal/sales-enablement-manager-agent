import importlib.util
import pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "skills/sales-enablement-manager-agent/scripts/name_guard.py"
spec = importlib.util.spec_from_file_location("name_guard", P)
ng = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ng)

NAMES = ["Bluepine Supplies", "Harborlane"]


def test_customer_name_flagged_unless_consented():
    text = "Teams like Bluepine Supplies and Harborlane use it."
    assert len(ng.scan(text, NAMES)) == 2
    assert len(ng.scan(text, NAMES, consented=["Harborlane"])) == 1


def test_whole_word_only():
    assert ng.scan("Harborlanelike tools", NAMES) == []


def test_personal_greeting_and_polite_greeting():
    assert any("greeting" in m for _, m in ng.scan("Hi Priya, thanks.", []))
    assert ng.scan("Hello Team, thanks.", []) == []


def test_placeholders():
    hits = ng.scan("It takes <confirmed time>. Call [REP NAME].", [])
    assert len(hits) == 2


def test_every_gap_in_the_reply_library_is_found():
    text = (P.parents[1] / "references/reply-template-library.md").read_text(encoding="utf-8")
    replies = [l for l in text.splitlines() if l.startswith(("- **Chat:**", "- **Email:**"))]
    assert len(replies) == 40
    for line in replies:
        assert len([m for _, m in ng.scan(line, []) if "placeholder" in m]) == line.count("<"), line
