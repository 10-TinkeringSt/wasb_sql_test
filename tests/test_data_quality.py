from test_helper import run_sql


def test_suppliers_assigned_alphabetically():
    # Catering Plus should be id 1 - alphabetically first
    out = run_sql(
        "SELECT supplier_id FROM memory.default.supplier WHERE name = 'Catering Plus'"
    )
    assert out == "1"


def test_no_orphaned_expense_employee_ids():
    out = run_sql(
        "SELECT COUNT(*) FROM memory.default.expense x "
        "LEFT JOIN memory.default.employee e ON x.employee_id = e.employee_id "
        "WHERE e.employee_id IS NULL"
    )
    assert out == "0"


def test_no_negative_or_zero_expense_amounts():
    out = run_sql(
        "SELECT COUNT(*) FROM memory.default.expense "
        "WHERE unit_price <= 0 OR quantity <= 0"
    )
    assert out == "0"
