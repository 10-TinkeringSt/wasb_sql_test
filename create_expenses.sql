CREATE TABLE memory.default.expense (
    employee_id TINYINT,
    unit_price DECIMAL(8, 2),
    quantity TINYINT
);

-- mapped from finance/receipts_from_last_night, one row per file
INSERT INTO memory.default.expense (employee_id, unit_price, quantity) VALUES
    (3, 6.50, 14),    -- Alex - drinkies.txt
    (3, 11.00, 20),   -- Alex - drinks.txt
    (3, 22.00, 18),   -- Alex - drinkss.txt
    (3, 13.00, 75),   -- Alex - duh_i_think_i_got_too_many.txt
    (9, 300.00, 1),   -- Andrea - mexico flight
    (4, 40.00, 9),    -- Darren - ubers
    (2, 17.50, 4);    -- Umberto - kebabs
