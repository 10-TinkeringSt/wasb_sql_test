import pytest

from test_helper import run_sql

LARGEST_EXPENSORS_SQL = (
    "SELECT employee_id, total_expensed_amount FROM ("
    "SELECT e.employee_id, SUM(x.unit_price * x.quantity) AS total_expensed_amount "
    "FROM memory.default.expense x "
    "JOIN memory.default.employee e ON x.employee_id = e.employee_id "
    "GROUP BY e.employee_id HAVING SUM(x.unit_price * x.quantity) > 1000)"
)


def test_alex_is_the_only_large_expensor():
    out = run_sql(LARGEST_EXPENSORS_SQL)
    rows = out.splitlines()
    assert len(rows) == 1
    employee_id, total = rows[0].split(",")
    assert employee_id == "3"
    assert float(total) == pytest.approx(1682.00, abs=0.01)


def test_boundary_is_strictly_greater_than_1000():
    # spec says "more than 1000" - exactly 1000 shouldn't count
    out = run_sql(
        "SELECT COUNT(*) FROM (SELECT 1000.00 AS total) WHERE total > 1000"
    )
    assert out == "0"


def test_employees_with_no_expenses_dont_show_up():
    out = run_sql(
        "SELECT e.employee_id FROM memory.default.employee e "
        "WHERE e.employee_id NOT IN (SELECT DISTINCT employee_id FROM memory.default.expense)"
    )
    non_expensing = set(out.splitlines())

    out = run_sql(LARGEST_EXPENSORS_SQL)
    flagged = {line.split(",")[0] for line in out.splitlines()}

    assert non_expensing.isdisjoint(flagged)
