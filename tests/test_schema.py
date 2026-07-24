from test_helper import run_sql


def test_employee_table_has_all_nine_rows():
    out = run_sql("SELECT COUNT(*) FROM memory.default.employee")
    assert out == "9"


def test_expense_table_has_all_seven_receipts():
    out = run_sql("SELECT COUNT(*) FROM memory.default.expense")
    assert out == "7"


def test_invoice_and_supplier_row_counts():
    out = run_sql("SELECT COUNT(*) FROM memory.default.invoice")
    assert out == "6"
    out = run_sql("SELECT COUNT(*) FROM memory.default.supplier")
    assert out == "5"


def test_employee_id_and_manager_id_are_tinyint():
    out = run_sql(
        "SELECT column_name, data_type FROM memory.information_schema.columns "
        "WHERE table_schema = 'default' AND table_name = 'employee' "
        "AND column_name IN ('employee_id', 'manager_id')"
    )
    types = dict(line.split(",") for line in out.splitlines())
    assert types.get("employee_id") == "tinyint"
    assert types.get("manager_id") == "tinyint"


def test_invoice_due_dates_are_dynamically_derived_from_current_date():
    # due_date is hardcoded in create_invoices.sql rather than derived from
    # CURRENT_DATE, so this only holds on the day it was written - flagging
    # it here rather than fixing it
    expected = run_sql(
        "SELECT CAST(last_day_of_month(date_add('month', 1, CURRENT_DATE)) AS VARCHAR)"
    )
    actual = run_sql(
        "SELECT CAST(due_date AS VARCHAR) FROM memory.default.invoice i "
        "JOIN memory.default.supplier s ON i.supplier_id = s.supplier_id "
        "WHERE s.name = 'Dave''s Discos'"
    )
    assert actual == expected
