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


def cli(names, text, *more, raw=None):
    import contextlib, io, tempfile
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        n, f = pathlib.Path(tmp, "n.txt"), pathlib.Path(tmp, "page.md")
        n.write_bytes(raw if raw is not None else names.encode())
        f.write_text(text, encoding="utf-8")
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                rc = ng.main(["--names", str(n), *([str(f)] if text else []), *[m.replace("TMP", tmp) for m in more]])
            except SystemExit as e:
                rc = e.code
    return rc, out.getvalue()


def test_a_list_saved_by_excel_and_a_name_over_two_lines():
    text = "We built it for Big Corp.\nThanks to Kim\nLee for the idea.\n"
    for raw in ("\ufeffBig Corp\r\nKim Lee\r\n".encode("utf-8"), "Big Corp\r\nKim Lee\r\n".encode("utf-16")):
        rc, out = cli("", text, raw=raw)
        assert rc == 1 and "2 finding(s)" in out and "page.md:2:" in out, out


def test_nothing_checked_is_never_a_pass():
    assert cli("Big Corp\n", "")[0] == 2
    assert cli("", "Hello all")[0] == 2
    assert cli("# only a comment\n", "Hello all")[0] == 2
    assert cli("Big Corp\n", "Hello all", "TMP/not-there.md")[0] == 2
    rc, out = cli("name\nBig Corp\n", "Your name goes here")
    assert rc == 0 and "1 file read, 1 name" in out


def test_hello_world_is_not_a_person():
    assert ng.scan("Hello World", []) == []


# Sweep of 2 January 2027: names that went through without a word.
def test_a_name_written_another_way_is_found():
    for name, text in (("O'Brien", "Thanks to O’Brien."), ("O’Brien", "Thanks to O'Brien."), ("Harborlane", "It is _Harborlane_ again."),
                       ("Müller Bau", "We know Müller Bau."), ("Smith & Sons", "Ask Smith &amp; Sons."), ("Kim Lee", "Ask Kim&nbsp;Lee."),
                       ("Jean-Luc", "Ask Jean‑Luc."), ("Bluepine", "Ask Blue­pine.")):
        assert len(ng.scan(text, [name])) == 1, (name, text)
        assert ng.scan(text, [name], consented=[name]) == [], name
    assert ng.scan("Harborlanes and XHarborlane", ["Harborlane"]) == []


def test_every_greeting_of_a_line_is_looked_at():
    for text in ('1,"Hello Team, thanks.","Hi Priya, thanks."', "Hi André, thanks.", "Dear Élodie,", "Hey McKenna,", "Dear Dr. Lee,", "Dear Mr. Lee,"):
        assert len([m for _, m in ng.scan(text, []) if "greeting" in m]) == 1, text
    for text in ("Hello Team", "Hi there", "Hello CEOs", "Hi FAQ", "hi Priya is no greeting of ours"):
        assert ng.scan(text, []) == [], text
