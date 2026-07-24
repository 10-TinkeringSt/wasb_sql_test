CREATE TABLE memory.default.supplier (
    supplier_id TINYINT,
    name VARCHAR
);

INSERT INTO memory.default.supplier (supplier_id, name) VALUES
    (1, 'Catering Plus'),
    (2, 'Dave''s Discos'),
    (3, 'Entertainment tonight'),
    (4, 'Ice Ice Baby'),
    (5, 'Party Animals');

CREATE TABLE memory.default.invoice (
    supplier_id TINYINT,
    invoice_ammount DECIMAL(8, 2),
    due_date DATE
);

-- due dates worked out by hand from "N months from now" (today = 2026-07-24), rounded to end of month
INSERT INTO memory.default.invoice (supplier_id, invoice_ammount, due_date) VALUES
    (5, 6000.00, DATE '2026-10-31'),
    (1, 2000.00, DATE '2026-09-30'),
    (1, 1500.00, DATE '2026-10-31'),
    (2, 500.00, DATE '2026-08-31'),
    (3, 6000.00, DATE '2026-10-31'),
    (4, 4000.00, DATE '2027-01-31');
