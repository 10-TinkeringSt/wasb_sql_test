from test_helper import run_sql

CYCLE_SQL = """
WITH RECURSIVE mgr_chain (start_id, employee_id, manager_id, path) AS (
    SELECT employee_id AS start_id, employee_id, manager_id, ARRAY[employee_id] AS path
    FROM memory.default.employee
    UNION ALL
    SELECT mc.start_id, e.employee_id, e.manager_id, mc.path || e.employee_id
    FROM mgr_chain mc
    JOIN memory.default.employee e ON mc.manager_id = e.employee_id
    WHERE mc.manager_id != mc.start_id AND cardinality(mc.path) < 10
)
SELECT start_id FROM mgr_chain WHERE manager_id = start_id ORDER BY start_id
"""


def test_known_cycle_is_detected():
    # Ian(1) -> Darren(4) -> Umberto(2) -> Ian, planted in employee_index.csv
    out = run_sql(CYCLE_SQL)
    assert out.splitlines() == ["1", "2", "4"]


def test_upstream_employees_not_flagged():
    # Lisa(7) -> Gemma(6) -> Ian eventually hits the cycle above, but 6 and 7
    # aren't part of the loop themselves
    out = run_sql(CYCLE_SQL)
    flagged = set(out.splitlines())
    assert "6" not in flagged
    assert "7" not in flagged
