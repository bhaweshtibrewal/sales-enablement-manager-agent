import contextlib
import importlib.util
import io
import pathlib
import tempfile

S = pathlib.Path(__file__).resolve().parents[1] / "skills/sales-enablement-manager-agent/scripts"
spec = importlib.util.spec_from_file_location("count_questions", S / "count_questions.py")
q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(q)


def run(*texts, extra=(), words=None, me="Mira"):
    out, err = io.StringIO(), io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        files = []
        for i, t in enumerate(texts):
            p = pathlib.Path(tmp, f"Chat with Zelda {i}.txt")
            p.write_text(t, encoding="utf-8")
            files.append(str(p))
        if words is not None:
            p = pathlib.Path(tmp, "w.csv")
            p.write_text(words, encoding="utf-8")
            extra = [*extra, "--words", str(p)]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = q.main(["--me", me, *files, *extra])
    assert "Zelda" not in out.getvalue() + err.getvalue()
    return rc, out.getvalue(), err.getvalue()


def row(out, name):
    return next(l for l in out.splitlines() if name in l).split(name)[1].split()


def test_sample_chats():
    rc, out, _ = run(*[p.read_text(encoding="utf-8") for p in sorted((S / "sample-chats").glob("*.txt"))])
    assert rc == 0
    assert row(out, "What does it cost?")[:3] == ["4", "0", "2"]
    assert row(out, "Is my data safe?") == ["1", "1", "0", "-"]
    assert row(out, "Send me details")[:3] == ["1", "0", "1"]
    assert "300" not in out and "Mira" not in out


def test_empty_file():
    for text in ("", "\n\n", "just some words\n"):
        rc, out, err = run(text)
        assert rc == 1 and out == "" and "no messages" in err


def test_one_message_from_me_only():
    rc, out, _ = run("31/12/2026, 09:00 - Mira: Hello\n")
    assert rc == 0 and "none of the 20 questions" in out


def test_comma_quote_colon_and_number_in_a_message():
    rc, out, _ = run('31/12/2026, 09:00 - Li, "the boss": how much: 1,234.50 or less?\n31/12/2026, 09:30 - Mira: ok\n')
    assert rc == 0 and row(out, "What does it cost?") == ["1", "0", "1", "30", "min"]


def test_dates():
    text = "03/04/2026, 09:00 - A: price?\n04/04/2026, 09:00 - Mira: 5\n"
    rc, _, err = run(text)
    assert rc == 1 and "two ways" in err
    rc, out, _ = run(text, extra=["--dates", "dmy"])
    assert rc == 0 and row(out, "What does it cost?")[3:] == ["24", "h"]
    rc, _, err = run("31/02/2026, 09:00 - A: price?\n31/02/2026, 10:00 - Mira: 5\n")
    assert rc == 1 and "does not exist" in err
    rc, _, err = run("31/12/2026, 09:00 - A: hi\n01/01/2027, 09:00 - Mira: 5\n", "12/31/2026, 09:00 - A: hi\n12/31/2026, 09:00 - Mira: 5\n")
    assert rc == 1 and "Run them apart" in err


def test_twelve_hour_clock_with_invisible_marks():
    rc, out, _ = run("‎[12/31/26, 11:50:00 AM] A: price?\n[12/31/26, 12:10:00 PM] Mira: 5\n")
    assert rc == 0 and row(out, "What does it cost?")[3:] == ["20", "min"]


def test_wrong_name_and_missing_column():
    rc, _, err = run("31/12/2026, 09:00 - A: price?\n", me="Nobody")
    assert rc == 1 and "never wrote" in err
    rc, _, err = run("31/12/2026, 09:00 - Mira: x\n", words="number\n1\n")
    assert rc == 1 and "missing column words" in err


def test_own_words_and_discount_is_not_counted_as_price():
    rc, out, _ = run("31/12/2026, 09:00 - A: kitna lagega?\n31/12/2026, 09:05 - A: best price please\n31/12/2026, 09:30 - Mira: 5\n", words="number,words\n1,kitna|kimat\n")
    assert rc == 0 and row(out, "What does it cost?")[0] == "1" and row(out, "Can I have a discount?")[0] == "1"


def test_a_question_nobody_expected_is_pointed_at():
    rc, out, _ = run("31/12/2026, 09:00 - A: do you like blue?\n31/12/2026, 09:30 - Mira: yes\n")
    assert rc == 0 and "chat 1 line 1" in out and "blue" not in out


def test_a_day_that_is_the_same_both_ways_is_not_unclear():
    rc, out, err = run("12/12/2026, 10:00 - Zelda: How much is it?\n12/12/2026, 10:30 - Mira: It is 40.\n")
    assert rc == 0 and "unclear" not in err and row(out, "What does it cost?")[3:] == ["30", "min"]
    # one unclear date in the file still stops the run
    rc, _, err = run("12/12/2026, 10:00 - Zelda: How much is it?\n03/04/2027, 10:30 - Mira: It is 40.\n")
    assert rc == 1 and "--dates dmy" in err


def test_a_phone_that_types_curly_apostrophes():
    # iPhones write ’ and not ', so "What's included" was in none of the 20
    rc, out, _ = run("31/12/2026, 09:00 - A: What’s included\n31/12/2026, 09:30 - Mira: all\n")
    assert rc == 0 and row(out, "What exactly do I get?")[0] == "1", out
    rc, out, _ = run("31/12/2026, 09:00 - A: c’est combien\n31/12/2026, 09:30 - Mira: 5\n", words="number,words\n1,c'est combien\n")
    assert rc == 0 and row(out, "What does it cost?")[0] == "1", out
