import contextlib
import importlib.util
import io
import pathlib
import tempfile

S = pathlib.Path(__file__).resolve().parents[1] / "skills/chief-revenue-officer-agent/scripts"
spec = importlib.util.spec_from_file_location("first_accounts", S / "first_accounts.py")
f = importlib.util.module_from_spec(spec)
spec.loader.exec_module(f)
HEAD = "id,came_to_us,has_problem,trigger,trigger_on,pays_alone,warm_route,may_contact,contacted_on,replied\n"


def run(text, *extra):
    out, err = io.StringIO(), io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "a.csv")
        p.write_text(text, encoding="utf-8")
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = f.main([str(p), "--today", "2026-04-03", *extra])
    return rc, out.getvalue(), err.getvalue()


def test_worked_example():
    rc, out, _ = run((S / "accounts.csv").read_text(encoding="utf-8"))
    assert rc == 0
    for line in ("(3 of 10 places)", "1. AG-01  12 points", "2. AG-02  10 points", "3. AG-03  7 points", "AG-05  6 points now, up to 10",
                 "AG-07  7 points now, up to 10: do they have the problem", "AG-04 (6), AG-06 (3)", "AG-08, AG-09", "1 answered or a week old"):
        assert line in out, line


def test_empty_file():
    for text in ("", HEAD):
        rc, out, err = run(text)
        assert rc == 1 and out == "" and err


def test_one_row():
    rc, out, _ = run(HEAD + "A1,yes,yes,,,yes,no,yes,,\n")
    assert rc == 0 and "A1  9 points" in out and "Leave the other 9 places empty" in out


def test_comma_and_quote_in_a_field():
    rc, out, _ = run(HEAD + 'A1,yes,yes,"moved, to a ""bigger"" office",2026-04-01,yes,no,yes,,\n')
    assert rc == 0 and 'moved, to a "bigger" office 2 days ago' in out
    rc, out, _ = run(HEAD + "A1,yes,yes,moved, to a bigger office,2026-04-01,yes,no,yes,,\n")
    assert rc == 2 and "needs quotes" in out


def test_a_number_where_yes_or_no_belongs():
    rc, out, _ = run(HEAD + 'A1,yes,yes,,,"1,234.50",no,yes,,\n')
    assert rc == 2 and "pays_alone must be yes, no or unknown" in out


def test_dates():
    row = HEAD + "A1,yes,yes,moved,05/03/2026,yes,no,yes,,\n"
    rc, out, _ = run(row)
    assert rc == 2 and "two ways" in out
    rc, out, _ = run(row, "--dates", "dmy")
    assert rc == 0 and "29 days ago" in out
    rc, out, _ = run(HEAD + "A1,yes,yes,moved,2026-02-30,yes,no,yes,,\n")
    assert rc == 2 and "not a date" in out


def test_missing_column_is_named():
    rc, _, err = run("id,came_to_us\nA1,yes\n")
    assert rc == 1 and "has_problem" in err


def test_no_permission_never_gets_on_the_list():
    rc, out, _ = run(HEAD + "A1,yes,yes,moved,2026-04-01,yes,yes,no,,\nA2,yes,yes,moved,2026-04-01,yes,yes,,,\n")
    first = out[:out.index("LEFT OUT")]
    assert rc == 0 and "A1" not in first and "A2  14 points" in first and "Check first that you may contact" in first


def test_replies_are_read_only_from_twenty_on():
    rows = [f"C{i},{'yes' if i < 8 else 'no'},yes,,,{'yes' if i % 2 else 'no'},no,yes,2026-03-01,{'yes' if i < 6 else 'no'}\n" for i in range(20)]
    rc, out, _ = run(HEAD + "".join(rows[:19]))
    assert rc == 0 and "19 answered or a week old" in out
    rc, out, _ = run(HEAD + "".join(rows))
    assert "came to you: 6 of 8 replied. Without it: 0 of 12." in out
    assert "can pay alone: 3 of 10 replied. Without it: 3 of 10. It does not help" in out and "Too few on one side" in out


PROVEN = HEAD.strip() + ",site,problem_seen,trigger_seen,pays_seen\n"


def test_a_yes_with_no_proof_is_unknown():
    rc, out, _ = run(PROVEN + "A1,yes,yes,moved,2026-04-01,yes,no,yes,,,a.example,I think so,,\n")
    assert rc == 0 and "(0 of 10 places)" in out and "A1: problem_seen, trigger_seen, pays_seen" in out
    assert "A1  4 points now, up to 9: do they have the problem today?" in out
    rc, out, _ = run(PROVEN + 'A1,yes,yes,moved,2026-04-01,yes,no,yes,,,a.example,"their mail 2026-03-30",https://a.example/news,call 2026-03-30\n')
    assert rc == 0 and "1. A1  12 points" in out and "NO PROOF" not in out
    assert "NO PROOF COLUMNS" in run(HEAD + "A1,yes,yes,,,yes,no,yes,,\n")[1]


def test_the_search_for_the_open_question():
    row = PROVEN + "A1,yes,unknown,,,yes,no,yes,,,https://www.a.example/start,,,call 2026-03-30\n"
    out = run(row, "--words", 'monthly report, "spreadsheet"')[1]
    assert 'search: site:a.example ("monthly report" OR "spreadsheet")' in out
    assert "search:" not in run(row)[1]


def test_a_file_as_spreadsheets_save_it():
    row = HEAD + 'A1,yes,yes,"moved, then hired",2026-04-01,yes,no,yes,,\n'
    for text in (row.replace('"moved, then hired"', "moved").replace(",", ";"), row.replace('"moved, then hired"', "moved").replace(",", "\t"), row):
        for code in ("utf-8", "utf-8-sig", "utf-16"):
            out = io.StringIO()
            with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                p = pathlib.Path(tmp, "a.csv")
                p.write_bytes(text.encode(code))
                rc = f.main([str(p), "--today", "2026-04-03"])
            assert rc == 0 and "1. A1  12 points" in out.getvalue(), (code, text, out.getvalue())
