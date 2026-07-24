SELECT
    e.employee_id,
    e.first_name || ' ' || e.last_name AS employee_name,
    e.manager_id,
    m.first_name || ' ' || m.last_name AS manager_name,
    SUM(x.unit_price * x.quantity) AS total_expensed_amount
FROM memory.default.expense x
JOIN memory.default.employee e ON x.employee_id = e.employee_id
JOIN memory.default.employee m ON e.manager_id = m.employee_id
GROUP BY e.employee_id, e.first_name, e.last_name, e.manager_id, m.first_name, m.last_name
HAVING SUM(x.unit_price * x.quantity) > 1000
ORDER BY total_expensed_amount DESC;
