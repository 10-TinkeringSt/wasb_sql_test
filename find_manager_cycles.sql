WITH RECURSIVE mgr_chain (start_id, employee_id, manager_id, path) AS (
    SELECT
        employee_id AS start_id,
        employee_id,
        manager_id,
        ARRAY[employee_id] AS path
    FROM memory.default.employee

    UNION ALL

    SELECT
        mc.start_id,
        e.employee_id,
        e.manager_id,
        mc.path || e.employee_id
    FROM mgr_chain mc
    JOIN memory.default.employee e ON mc.manager_id = e.employee_id
    WHERE mc.manager_id != mc.start_id
      AND cardinality(mc.path) < 10
)
SELECT
    start_id AS employee_id,
    array_join(path, ',') AS cycle
FROM mgr_chain
WHERE manager_id = start_id
ORDER BY employee_id;
