import contextlib
import datetime as dt
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("cash_out", ROOT / "skills/chief-financial-officer-agent/scripts/cash_out.py")
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
HEAD = "kind,what,amount,every,from,to,customers,new,leave,fee,cost,paid_after\n"
CASH = HEAD + "cash,bank,1000,once,2026-12-31,,,,,,,\n"


def run(data, *args):
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        p = pathlib.Path(tmp) / "plan.csv"
        p.write_bytes(data if isinstance(data, bytes) else data.encode())
        try:
            code = w.main([str(p), *args])
        except SystemExit as e:
            code = e.code
    return code, out.getvalue()


def test_what_cannot_be_read_stops_the_run():
    for data in ("", HEAD, CASH, "kind,what,amount\ncash,b,1\n", HEAD + "out,rent,5,month,2027-01-01,,,,,,,\n",
                 CASH + "out,rent,five,month,2027-01-01,,,,,,,\n", CASH + "out,rent,5,month,31/01/2027,,,,,,,\n",
                 CASH + "out,rent,5,fortnight,2027-01-01,,,,,,,\n", CASH + "spend,rent,5,month,2027-01-01,,,,,,,\n",
                 CASH + "cash,other,5,once,2026-12-31,,,,,,,\n", CASH + "out,rent,-5,month,2027-01-01,,,,,,,\n"):
        code, out = run(data)
        assert code == 2 and "cash_out:" in out, (data, out)


def test_the_day_by_hand():
    # 1,000 - 400 on 10 Jan, 10 Feb and 10 Mar: under zero on 10 March
    code, out = run(CASH + "out,rent,400,month,2027-01-10,,,,,,,\n")
    assert code == 1 and "GONE ON Wednesday 2027-03-10, in 69 days" in out, out
    # exactly zero is not gone
    code, out = run(CASH + "out,rent,500,month,2027-01-10,2027-02-28,,,,,,\n")
    assert code == 0 and "LASTS FOR ALL 24 MONTHS. The lowest point is 0 on 2027-02-10" in out, out


def test_the_31st_stays_the_last_day_of_the_month():
    days = [d for d, _ in w.moves({"kind": "out", "amount": 1, "every": 1, "from": dt.date(2027, 1, 31), "to": None}, dt.date(2026, 12, 31), dt.date(2027, 4, 30))]
    assert days == [dt.date(2027, 1, 31), dt.date(2027, 2, 28), dt.date(2027, 3, 31), dt.date(2027, 4, 30)], days


def test_a_yearly_bill_is_what_the_usual_sum_forgets():
    code, out = run(CASH + "out,tools,50,month,2027-01-10,,,,,,,\nout,tax,\"1,000.00\",once,2027-02-01,,,,,,,\n")
    assert code == 1 and "GONE ON Monday 2027-02-01" in out and "says 20.0 months. The calendar says 1.1" in out, out


def test_plan_customers_fee_and_payout_day():
    p = {"kind": "plan", "amount": 100.0, "every": 1, "from": None, "to": None, "count": 10.0, "new": 2.0, "leave": 0.1, "pct": 0.05, "flat": 0.5, "cost": 1.0, "after": "next-15"}
    got = list(w.moves(p, dt.date(2026, 12, 31), dt.date(2027, 1, 31)))
    assert got[0] == (dt.date(2027, 1, 15), 10 * 94.5), "December is on its way"
    assert got[1] == (dt.date(2027, 2, 15), 11 * 94.5) and got[2] == (dt.date(2027, 1, 28), -11), got


def test_a_customer_who_costs_more_than_he_pays_is_said():
    out = run(CASH + "plan,Mini,1,month,,,5,2,0,5% + 0.50,0.60,3\n")[1]
    assert "EVERY NEW CUSTOMER COSTS YOU MONEY" in out, out


def test_a_bill_before_the_balance_is_named():
    assert "NOT COUNTED, their day is over or is the day of the balance: old" in run(CASH + "out,old,5,once,2026-12-31,,,,,,,\nout,rent,5,month,2027-01-01,,,,,,,\n")[1]


def test_things_that_go_wrong_never_help():
    data = CASH + "out,rent,500,month,2027-01-10,,,,,,,\nin,client,200,month,2027-01-05,,,,,,,\nplan,P,10,month,,,3,1,5%,5%+0.5,0,7\n"
    code, out = run(data)
    base = w.dt.date.fromisoformat(out.split("GONE ON ")[1].split()[1].strip(","))
    part = out.split("IF ONE THING GOES WRONG:")[1].split("WHAT ONE CHANGE")[0]
    for line in part.strip().splitlines():
        assert w.dt.date.fromisoformat(line.split(", ")[0].split()[-1]) <= base, line


def test_quotes_semicolons_and_excel_marks():
    data = CASH + 'out,"rent, office",400,month,2027-01-10,,,,,,,\n'
    assert "stop rent, office" in run(data)[1]
    assert run((CASH + "out,rent,400,month,2027-01-10,,,,,,,\n").replace(",", ";").encode("utf-16"))[0] == 1
    assert run((CASH + "out,rent,\"1.234,50\",month,2027-01-10,,,,,,,\n").encode("utf-8-sig"))[0] == 1


def test_example():
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = w.main([str(ROOT / "examples/plan.csv")])
    assert code == 1 and "THE MONEY IS GONE ON" in out.getvalue()
